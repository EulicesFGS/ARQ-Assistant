"""Tests for SDD validation, traceability, and safe adapter generation."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from mcp_architect.services.sdd_tooling import (
    ValidationError,
    _validate_schema,
    _check_task_cycles,
    _active_exception_ids,
    apply_migration_manifest,
    check_adapters,
    distribute_snapshot,
    initialize_project,
    migration_inventory,
    sync_adapters,
    validate_sdd,
)
from mcp_architect.services.validation import validate_ai_specs


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]


class SddToolingTests(unittest.TestCase):
    def test_workflow_registry_schemas_are_structurally_valid(self) -> None:
        registry = json.loads((REPOSITORY_ROOT / "ai-specs/sdd/registry.json").read_text(encoding="utf-8"))
        schema = json.loads((REPOSITORY_ROOT / "ai-specs/sdd/schemas/registry.schema.json").read_text(encoding="utf-8"))
        self.assertEqual([], _validate_schema(registry, schema))

    def test_sync_generates_deterministic_outputs_and_check_detects_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            self._copy_adapter_sources(root)
            self.assertEqual([], sync_adapters(root, write=True))
            self.assertEqual([], check_adapters(root))
            generated_file = root / ".agents/skills/sdd-test/SKILL.md"
            self.assertIn("version=1.0.0", generated_file.read_text(encoding="utf-8"))
            generated_file.write_text(
                generated_file.read_text(encoding="utf-8").replace("Test skill", "Changed generated content"),
                encoding="utf-8",
            )
            self.assertTrue(any("drift" in item.lower() for item in check_adapters(root)))
            self.assertEqual([], sync_adapters(root, write=True))
            self.assertEqual([], check_adapters(root))

    def test_adapter_digest_is_independent_of_source_line_endings(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            self._copy_adapter_sources(root)
            source = root / "ai-specs/.skills/sdd-test/SKILL.md"
            original = source.read_bytes().replace(b"\r\n", b"\n")
            source.write_bytes(original.replace(b"\n", b"\r\n"))
            self.assertEqual([], sync_adapters(root, write=True))
            generated_file = root / ".agents/skills/sdd-test/SKILL.md"
            generated = generated_file.read_bytes()
            self.assertIn(hashlib.sha256(original).hexdigest().encode("ascii"), generated)

            source.write_bytes(original)
            self.assertEqual([], check_adapters(root))
            self.assertEqual([], sync_adapters(root, write=True))
            self.assertEqual(generated, generated_file.read_bytes())

            source.write_bytes(original.replace(b"Test skill", b"Changed skill"))
            self.assertTrue(any("drift" in item.lower() for item in check_adapters(root)))

    def test_distribution_installs_exact_commit_and_preserves_draft_governance(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            base = Path(temporary_directory)
            source = base / "source"
            target = base / "consumer"
            first_commit = self._create_distribution_source(source, "first version")
            self._commit_distribution_source(source, "second version")

            messages = distribute_snapshot(source, target, first_commit)

            installed_spec = target / "ai-specs/specs/distribution-test.md"
            self.assertEqual("# first version\n", installed_spec.read_text(encoding="utf-8"))
            installed_registry = json.loads(
                (target / "ai-specs/sdd/registry.json").read_text(encoding="utf-8")
            )
            self.assertEqual("draft", installed_registry["publisher"]["releaseStatus"])
            self.assertEqual(
                {"status": "pending", "approver": "", "evidence": ""},
                installed_registry["publisher"]["policyReview"],
            )
            self.assertIn(first_commit, messages[0])
            self.assertIn("Publisher status remains draft", messages[0])

            repeat_messages = distribute_snapshot(source, target, first_commit)
            self.assertIn("installed 0 new file(s)", repeat_messages[0])
            self.assertEqual("# first version\n", installed_spec.read_text(encoding="utf-8"))

    def test_distribution_conflicts_are_detected_before_any_write(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            base = Path(temporary_directory)
            source = base / "source"
            target = base / "consumer"
            self._create_distribution_source(source, "canonical")
            existing = target / "ai-specs/sdd/registry.json"
            existing.parent.mkdir(parents=True)
            existing.write_text("consumer-specific content", encoding="utf-8")

            with self.assertRaisesRegex(ValidationError, "no files were written"):
                distribute_snapshot(source, target, self._git(source, "rev-parse", "HEAD"))

            self.assertEqual("consumer-specific content", existing.read_text(encoding="utf-8"))
            self.assertFalse((target / "ai-specs/specs/distribution-test.md").exists())

    def test_distribution_requires_an_immutable_commit_or_version_ref(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            base = Path(temporary_directory)
            source = base / "source"
            target = base / "consumer"
            self._create_distribution_source(source, "canonical")

            with self.assertRaisesRegex(ValidationError, "full Git commit SHA"):
                distribute_snapshot(source, target, "main")

            self.assertFalse(target.exists())

    def test_distribution_accepts_matching_semver_tag_and_rejects_mismatched_tag(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            base = Path(temporary_directory)
            source = base / "source"
            target = base / "consumer"
            commit = self._create_distribution_source(source, "canonical")
            self._git(source, "tag", "v1.0.0")
            self._git(source, "tag", "v2.0.0")

            messages = distribute_snapshot(source, target, "v1.0.0")
            self.assertIn(commit, messages[0])

            other_target = base / "other-consumer"
            with self.assertRaisesRegex(ValidationError, "does not match registry publisher version"):
                distribute_snapshot(source, other_target, "v2.0.0")
            self.assertFalse(other_target.exists())

    def test_sync_refuses_to_overwrite_unmanaged_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            self._copy_adapter_sources(root)
            target = root / ".agents/skills/sdd-test/SKILL.md"
            target.parent.mkdir(parents=True)
            target.write_text("keep this file", encoding="utf-8")
            result = sync_adapters(root, write=True)
            self.assertTrue(any("Refusing to overwrite" in item for item in result))
            self.assertEqual("keep this file", target.read_text(encoding="utf-8"))

    def test_adapter_check_detects_stale_generated_skill_directories(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            self._copy_adapter_sources(root)
            self.assertEqual([], sync_adapters(root, write=True))
            shutil.rmtree(root / "ai-specs/.skills/sdd-test")
            errors = check_adapters(root)
            self.assertTrue(any("Stale generated adapter" in item for item in errors))

    def test_init_is_non_destructive_and_rejects_collisions_before_copy(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory)
            destination = target / "ai-specs/sdd/project"
            destination.mkdir(parents=True)
            existing = destination / "constitution.md"
            existing.write_text("user content", encoding="utf-8")
            with self.assertRaises(ValidationError):
                initialize_project(REPOSITORY_ROOT, target)
            self.assertEqual("user content", existing.read_text(encoding="utf-8"))
            self.assertFalse((destination / "change/spec.md").exists())

    def test_init_repeats_safely_and_adds_missing_templates_only(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory)
            initialize_project(REPOSITORY_ROOT, target)
            original = target / "ai-specs/sdd/project/constitution.md"
            original_content = original.read_text(encoding="utf-8")
            missing = target / "ai-specs/sdd/project/change/tasks.md"
            missing.unlink()
            initialize_project(REPOSITORY_ROOT, target)
            self.assertEqual(original_content, original.read_text(encoding="utf-8"))
            self.assertTrue(missing.is_file())

    def test_migration_inventory_is_read_only_and_marks_existing_assets_for_review(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "AGENTS.md").write_text("local instructions", encoding="utf-8")
            inventory = migration_inventory(root)
            self.assertEqual("read-only-inventory", inventory["mode"])
            self.assertEqual("AGENTS.md", inventory["items"][0]["path"])
            self.assertEqual("local instructions", (root / "AGENTS.md").read_text(encoding="utf-8"))

    def test_approved_migration_manifest_copies_without_removing_source(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            schema_target = root / "ai-specs/sdd/schemas/migration-manifest.schema.json"
            schema_target.parent.mkdir(parents=True)
            shutil.copyfile(
                REPOSITORY_ROOT / "ai-specs/sdd/schemas/migration-manifest.schema.json",
                schema_target,
            )
            source = root / ".cursor/rules/legacy.mdc"
            source.parent.mkdir(parents=True)
            content = b"# Existing project rule\n"
            source.write_bytes(content)
            manifest = {
                "schemaVersion": "1.0.0",
                "migrationId": "MIG-LEGACY-RULE",
                "status": "approved",
                "approvedBy": "Project owner",
                "approvedAt": "2026-12-12",
                "items": [
                    {
                        "source": ".cursor/rules/legacy.mdc",
                        "target": "ai-specs/.agents/legacy-rule.md",
                        "action": "copy",
                        "sha256": hashlib.sha256(content).hexdigest(),
                    }
                ],
            }
            manifest_path = root / "migration.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            apply_migration_manifest(root, manifest_path)
            self.assertEqual(content, source.read_bytes())
            self.assertEqual(content, (root / manifest["items"][0]["target"]).read_bytes())

    def test_migration_manifest_rejects_unapproved_or_changed_sources(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            schema_target = root / "ai-specs/sdd/schemas/migration-manifest.schema.json"
            schema_target.parent.mkdir(parents=True)
            shutil.copyfile(
                REPOSITORY_ROOT / "ai-specs/sdd/schemas/migration-manifest.schema.json",
                schema_target,
            )
            source = root / "old.md"
            source.write_text("Old rule", encoding="utf-8")
            manifest = {
                "schemaVersion": "1.0.0",
                "migrationId": "MIG-UNAPPROVED",
                "status": "draft",
                "approvedBy": "Project owner",
                "approvedAt": "2026-12-12",
                "items": [
                    {
                        "source": "old.md",
                        "target": "ai-specs/.agents/old.md",
                        "action": "copy",
                        "sha256": hashlib.sha256(b"Old rule").hexdigest(),
                    }
                ],
            }
            manifest_path = root / "migration.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(ValidationError):
                apply_migration_manifest(root, manifest_path)
            manifest["status"] = "approved"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            source.write_text("Changed rule", encoding="utf-8")
            with self.assertRaises(ValidationError):
                apply_migration_manifest(root, manifest_path)
            self.assertFalse((root / "ai-specs/.agents/old.md").exists())

    def test_migration_rejects_target_symlink_escaping_canonical_namespace(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            schema_target = root / "ai-specs/sdd/schemas/migration-manifest.schema.json"
            schema_target.parent.mkdir(parents=True)
            shutil.copyfile(
                REPOSITORY_ROOT / "ai-specs/sdd/schemas/migration-manifest.schema.json",
                schema_target,
            )
            source = root / "old.md"
            content = b"Old rule"
            source.write_bytes(content)
            target_namespace = root / "ai-specs/.agents"
            target_namespace.parent.mkdir(parents=True, exist_ok=True)
            outside_namespace = root / "outputs"
            outside_namespace.mkdir()
            try:
                target_namespace.symlink_to(outside_namespace, target_is_directory=True)
            except OSError as error:
                self.skipTest(f"Creating a directory symlink is unavailable: {error}")
            manifest = {
                "schemaVersion": "1.0.0",
                "migrationId": "MIG-SYMLINK",
                "status": "approved",
                "approvedBy": "Project owner",
                "approvedAt": "2026-12-12",
                "items": [
                    {
                        "source": "old.md",
                        "target": "ai-specs/.agents/old.md",
                        "action": "copy",
                        "sha256": hashlib.sha256(content).hexdigest(),
                    }
                ],
            }
            manifest_path = root / "migration.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(ValidationError):
                apply_migration_manifest(root, manifest_path)
            self.assertFalse((outside_namespace / "old.md").exists())

    def test_traceability_schema_rejects_malformed_requirement_identifiers(self) -> None:
        schema = json.loads(
            (REPOSITORY_ROOT / "ai-specs/sdd/schemas/traceability.schema.json").read_text(encoding="utf-8")
        )
        trace = {
            "changeId": "CHG-VALIDATION",
            "requirements": [],
            "specifications": [
                {"id": "SPEC-1", "requirementIds": ["REQ-invalid"], "path": "spec.md"}
            ],
            "tasks": [],
            "tests": [],
            "approvedExceptions": [],
        }
        errors = _validate_schema(trace, schema)
        self.assertTrue(any("does not match pattern" in error for error in errors))

    def test_task_dependency_cycle_is_reported(self) -> None:
        errors: list[str] = []
        trace = {
            "tasks": [
                {"id": "TASK-A", "dependsOn": ["TASK-B"]},
                {"id": "TASK-B", "dependsOn": ["TASK-A"]},
            ]
        }
        _check_task_cycles(trace, "traceability.json", errors)
        self.assertTrue(any("cyclic task dependency" in error for error in errors))

    def test_expired_exceptions_do_not_satisfy_requirement_coverage(self) -> None:
        errors: list[str] = []
        trace = {
            "approvedExceptions": [
                {"requirementId": "REQ-OLD", "expiresAt": "2026-01-01"}
            ]
        }
        active = _active_exception_ids(trace, "traceability.json", errors, today=date(2026, 2, 1))
        self.assertNotIn("REQ-OLD", active)
        self.assertTrue(any("expired" in error for error in errors))

    def test_existing_mcp_validator_reports_no_missing_canonical_sources(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(REPOSITORY_ROOT)}):
            result = validate_ai_specs()
        self.assertNotIn("Missing required canonical file: ai-specs/.commands/standard-doc-ARQ.md", result)
        self.assertNotIn("Missing required canonical file: ai-specs/.skills/standard-doc-ARQ/SKILL.md", result)

    def test_validator_detects_removed_canonical_file_and_its_broken_references(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            shutil.copytree(REPOSITORY_ROOT / "ai-specs", root / "ai-specs")
            (root / "ai-specs/.commands/standard-doc-ARQ.md").unlink()
            errors = validate_sdd(root, require_published=False)
            self.assertIn("Missing required canonical file: ai-specs/.commands/standard-doc-ARQ.md", errors)
            self.assertTrue(any("broken local link" in error for error in errors))

    def test_structural_validation_passes_without_certifying_draft_publisher(self) -> None:
        errors = validate_sdd(REPOSITORY_ROOT, require_published=False)
        self.assertEqual([], errors)

    def test_strict_validation_blocks_unpublished_corporate_release(self) -> None:
        errors = validate_sdd(REPOSITORY_ROOT)
        self.assertIn("Corporate publisher release is not published and approved", errors)
        self.assertIn("Corporate policy review has no recorded approver and evidence", errors)

    def _create_distribution_source(self, root: Path, specification: str) -> str:
        root.mkdir(parents=True)
        for relative in (
            "registry.json",
            "schemas/registry.schema.json",
        ):
            source = REPOSITORY_ROOT / "ai-specs/sdd" / relative
            destination = root / "ai-specs/sdd" / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
        spec_path = root / "ai-specs/specs/distribution-test.md"
        spec_path.parent.mkdir(parents=True, exist_ok=True)
        spec_path.write_text(f"# {specification}\n", encoding="utf-8")
        self._git(root, "init")
        self._git(root, "config", "user.name", "SDD Distribution Test")
        self._git(root, "config", "user.email", "sdd-test@example.invalid")
        self._git(root, "add", "ai-specs")
        self._git(root, "commit", "-m", "Create pinned SDD fixture")
        return self._git(root, "rev-parse", "HEAD")

    def _commit_distribution_source(self, root: Path, specification: str) -> str:
        spec_path = root / "ai-specs/specs/distribution-test.md"
        spec_path.write_text(f"# {specification}\n", encoding="utf-8")
        self._git(root, "add", "ai-specs/specs/distribution-test.md")
        self._git(root, "commit", "-m", "Update pinned SDD fixture")
        return self._git(root, "rev-parse", "HEAD")

    def _git(self, root: Path, *arguments: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(root), *arguments],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()

    def _copy_adapter_sources(self, root: Path) -> None:
        import shutil

        for relative in (
            "sdd/registry.json",
            "sdd/schemas/registry.schema.json",
        ):
            source = REPOSITORY_ROOT / "ai-specs" / relative
            target = root / "ai-specs" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
        skill = root / "ai-specs/.skills/sdd-test/SKILL.md"
        skill.parent.mkdir(parents=True, exist_ok=True)
        skill.write_text(
            "---\nname: sdd-test\ndescription: Test skill for validating generated adapters.\n---\n\n# Test skill\n",
            encoding="utf-8",
        )
        registry_path = root / "ai-specs/sdd/registry.json"
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
        registry["adapters"]["targets"] = [
            {
                "tool": "github-copilot",
                "kind": "agent-skills",
                "source": "ai-specs/.skills/sdd-*",
                "target": ".agents/skills",
                "mode": "generated",
                "documentation": "https://docs.github.com/"
            }
        ]
        registry["canonicalDirectories"] = ["sdd"]
        registry_path.write_text(json.dumps(registry), encoding="utf-8")
        (root / "AGENTS.md").write_text("Canonical direct reference", encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
