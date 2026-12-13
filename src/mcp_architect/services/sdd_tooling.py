"""Validation and safe generation for canonical SDD assets."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path
from pathlib import PurePosixPath
from typing import Any
from urllib.parse import urlparse


WORKFLOW_STAGES = [
    "Constitution",
    "Specify",
    "Clarify",
    "Plan",
    "Tasks",
    "Implement",
    "Validate",
]
SECRET_PATTERNS = (
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\b(?:ghp|gho|ghu|ghs|github_pat)_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/-]{24,}"),
    re.compile(r"(?i)\b(?:password|passwd|api[_-]?key|access[_-]?token)\s*[:=]\s*['\"]?(?!<|REDACTED|EXAMPLE|PLACEHOLDER)[A-Za-z0-9_./+=:-]{12,}"),
)
FRONTMATTER_FIELD = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):(?:\s*(.*))?$")
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


class ValidationError(ValueError):
    """Raised when an SDD command cannot safely complete."""


def _read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ValidationError(f"Missing JSON file: {path.as_posix()}") from error
    except json.JSONDecodeError as error:
        raise ValidationError(f"Invalid JSON in {path.as_posix()}: {error}") from error


def _inside(root: Path, candidate: Path) -> bool:
    try:
        candidate.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return True


def _has_symlink_component(root: Path, candidate: Path) -> bool:
    root = root.resolve()
    try:
        relative = candidate.absolute().relative_to(root)
    except ValueError:
        return True
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            return True
    return False


def _validate_schema(instance: Any, schema: dict[str, Any], location: str = "$") -> list[str]:
    errors: list[str] = []
    expected_type = schema.get("type")
    valid_types = {
        "object": isinstance(instance, dict),
        "array": isinstance(instance, list),
        "string": isinstance(instance, str),
        "boolean": isinstance(instance, bool),
        "integer": isinstance(instance, int) and not isinstance(instance, bool),
    }
    if expected_type is not None and (expected_type not in valid_types or not valid_types[expected_type]):
        return [f"{location}: expected {expected_type}"]

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{location}: expected constant {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{location}: value is not in the allowed set")

    if isinstance(instance, dict):
        for key in schema.get("required", []):
            if key not in instance:
                errors.append(f"{location}: missing required property {key}")
        properties = schema.get("properties", {})
        for key, value in instance.items():
            if key in properties:
                errors.extend(_validate_schema(value, properties[key], f"{location}.{key}"))
            elif schema.get("additionalProperties") is False:
                errors.append(f"{location}: unexpected property {key}")

    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            errors.append(f"{location}: requires at least {schema['minItems']} item(s)")
        if schema.get("uniqueItems") and len(instance) != len(_json_unique(instance)):
            errors.append(f"{location}: items must be unique")
        item_schema = schema.get("items")
        if item_schema:
            for index, value in enumerate(instance):
                errors.extend(_validate_schema(value, item_schema, f"{location}[{index}]"))

    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            errors.append(f"{location}: string is shorter than minLength")
        pattern = schema.get("pattern")
        if pattern and re.search(pattern, instance) is None:
            errors.append(f"{location}: value {instance!r} does not match pattern {pattern}")
        if schema.get("format") == "uri" and urlparse(instance).scheme not in {"https", "http"}:
            errors.append(f"{location}: expected an HTTP(S) URI")
        if schema.get("format") == "date":
            try:
                date.fromisoformat(instance)
            except ValueError:
                errors.append(f"{location}: expected an ISO 8601 date")
    return errors


def _json_unique(values: list[Any]) -> list[Any]:
    unique: list[Any] = []
    seen: set[str] = set()
    for value in values:
        encoded = json.dumps(value, sort_keys=True, ensure_ascii=False)
        if encoded not in seen:
            seen.add(encoded)
            unique.append(value)
    return unique


def _parse_frontmatter(text: str, source: str) -> tuple[dict[str, Any], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValidationError(f"{source}: YAML frontmatter must start on the first line")
    try:
        end = next(index for index in range(1, len(lines)) if lines[index].strip() == "---")
    except StopIteration as error:
        raise ValidationError(f"{source}: YAML frontmatter has no closing delimiter") from error

    metadata: dict[str, Any] = {}
    active_list: str | None = None
    for line_number, line in enumerate(lines[1:end], 2):
        if not line.strip():
            continue
        if line.startswith("  - ") and active_list:
            metadata[active_list].append(line[4:].strip().strip("'\""))
            continue
        match = FRONTMATTER_FIELD.match(line)
        if not match:
            raise ValidationError(f"{source}:{line_number}: unsupported frontmatter syntax")
        key, raw_value = match.groups()
        if key in metadata:
            raise ValidationError(f"{source}:{line_number}: duplicate frontmatter key {key}")
        value = (raw_value or "").strip().strip("'\"")
        if not value:
            metadata[key] = []
            active_list = key
        else:
            metadata[key] = value
            active_list = None
    return metadata, "\n".join(lines[end + 1 :]).strip() + "\n"


def _section_bullets(body: str, heading: str, source: str) -> list[str]:
    lines = body.splitlines()
    try:
        start = next(index for index, line in enumerate(lines) if line.strip() == heading)
    except StopIteration as error:
        raise ValidationError(f"{source}: required section is missing: {heading}") from error
    items: list[str] = []
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        if line.startswith("- "):
            items.append(line[2:].strip())
    return items


def _section_text(body: str, heading: str, source: str) -> str:
    lines = body.splitlines()
    try:
        start = next(index for index, line in enumerate(lines) if line.strip() == heading)
    except StopIteration as error:
        raise ValidationError(f"{source}: required section is missing: {heading}") from error
    content: list[str] = []
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        if line.strip():
            content.append(line.strip())
    return " ".join(content)


def _check_markdown_contracts(root: Path, errors: list[str]) -> None:
    agent_schema = _read_json(root / "ai-specs/sdd/schemas/agent.schema.json")
    skill_schema = _read_json(root / "ai-specs/sdd/schemas/skill.schema.json")
    command_schema = _read_json(root / "ai-specs/sdd/schemas/command.schema.json")
    agent_names: set[str] = set()
    skill_names: set[str] = set()
    command_metadata: list[tuple[str, dict[str, Any], str]] = []
    agent_dir = root / "ai-specs/.agents"
    for path in sorted(agent_dir.glob("sdd-*.md")):
        source = path.relative_to(root).as_posix()
        try:
            metadata, body = _parse_frontmatter(path.read_text(encoding="utf-8"), source)
            if metadata.get("name") != path.stem:
                errors.append(f"{source}: profile name must match its canonical filename")
            if metadata.get("name") in agent_names:
                errors.append(f"{source}: duplicate canonical agent name {metadata.get('name')}")
            agent_names.add(metadata.get("name", ""))
            agent = {
                **metadata,
                "role": _section_text(body, "## Role", source),
                "inputs": _section_bullets(body, "## Inputs", source),
                "outputs": _section_bullets(body, "## Outputs", source),
                "controls": _section_bullets(body, "## Controls", source),
                "acceptance": _section_bullets(body, "## Acceptance", source),
            }
            errors.extend(f"{source}: {item}" for item in _validate_schema(agent, agent_schema))
        except ValidationError as error:
            errors.append(str(error))

    skill_dir = root / "ai-specs/.skills"
    for path in sorted(skill_dir.glob("sdd-*/SKILL.md")):
        source = path.relative_to(root).as_posix()
        try:
            metadata, body = _parse_frontmatter(path.read_text(encoding="utf-8"), source)
            if metadata.get("name") != path.parent.name:
                errors.append(f"{source}: skill name must match its canonical directory")
            if metadata.get("name") in skill_names:
                errors.append(f"{source}: duplicate canonical skill name {metadata.get('name')}")
            skill_names.add(metadata.get("name", ""))
            contract = body.split("## Contract", 1)[-1].split("\n## ", 1)[0]
            fields: dict[str, str] = {}
            for line in contract.splitlines():
                match = re.match(r"^- \*\*([^*]+):\*\*\s*(.*)$", line)
                if match:
                    fields[match.group(1).lower()] = match.group(2).strip()
            skill = {
                **metadata,
                "inputs": [fields.get("inputs", "")],
                "outputs": [fields.get("outputs", "")],
                "dependencies": [part.strip() for part in fields.get("dependencies", "").split(";") if part.strip()],
                "owner": fields.get("owner", ""),
                "validation": [fields.get("validation", "")],
            }
            errors.extend(f"{source}: {item}" for item in _validate_schema(skill, skill_schema))
            if "## Procedure" not in body:
                errors.append(f"{source}: required section is missing: ## Procedure")
        except ValidationError as error:
            errors.append(str(error))

    command_dir = root / "ai-specs/.commands"
    for path in sorted(command_dir.glob("sdd-*.md")):
        source = path.relative_to(root).as_posix()
        try:
            metadata, _ = _parse_frontmatter(path.read_text(encoding="utf-8"), source)
            if metadata.get("name") != path.stem:
                errors.append(f"{source}: command name must match its canonical filename")
            command_metadata.append((source, metadata, path.stem))
            errors.extend(f"{source}: {item}" for item in _validate_schema(metadata, command_schema))
        except ValidationError as error:
            errors.append(str(error))
    for required_name in {
        "sdd-architect",
        "sdd-requirements",
        "sdd-planner",
        "sdd-implementer",
        "sdd-test-engineer",
        "sdd-validator",
    } - agent_names:
        errors.append(f"Missing required SDD agent profile: {required_name}")
    expected_commands = {f"sdd-{stage.lower()}" for stage in WORKFLOW_STAGES}
    for missing in expected_commands - {name for _, _, name in command_metadata}:
        errors.append(f"Missing required SDD stage command: {missing}")
    for source, metadata, _ in command_metadata:
        if metadata.get("agent") not in agent_names:
            errors.append(f"{source}: unknown agent profile {metadata.get('agent')}")
        if metadata.get("skill") not in skill_names:
            errors.append(f"{source}: unknown skill {metadata.get('skill')}")


def _check_links_and_secrets(root: Path, errors: list[str]) -> None:
    ai_specs = root / "ai-specs"
    candidates = [
        path
        for path in ai_specs.rglob("*")
        if path.is_file() and path.suffix.lower() in {".md", ".json", ".yaml", ".yml"}
    ]
    try:
        candidates.extend(path for path in expected_adapters(root) if path.is_file())
    except ValidationError as error:
        errors.append(str(error))
    for path in sorted(set(candidates)):
        relative = path.relative_to(root).as_posix()
        content = path.read_text(encoding="utf-8")
        for line_number, line in enumerate(content.splitlines(), 1):
            for pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    errors.append(f"{relative}:{line_number}: possible secret pattern detected")
            for match in LINK_PATTERN.finditer(line):
                target = match.group(1).split("#", 1)[0].strip().strip("<>")
                if not target or target.startswith("#") or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
                    continue
                resolved = (path.parent / target).resolve()
                if not _inside(root, resolved):
                    errors.append(f"{relative}:{line_number}: link escapes workspace: {target}")
                elif not resolved.exists():
                    errors.append(f"{relative}:{line_number}: broken local link: {target}")


def _load_adapters(root: Path) -> tuple[dict[str, Any], list[str]]:
    registry = _read_json(root / "ai-specs/sdd/registry.json")
    adapter_schema = _read_json(root / "ai-specs/sdd/schemas/registry.schema.json")
    return registry, _validate_schema(registry, adapter_schema)


def _expand_source(root: Path, pattern: str) -> list[Path]:
    if not pattern.startswith("ai-specs/"):
        candidate = root / pattern
        return [candidate] if candidate.is_file() and _inside(root, candidate) else []
    return sorted(
        path
        for path in root.glob(pattern)
        if (path.is_file() or path.is_dir()) and _inside(root, path)
    )


def _file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _generated_content(
    source: Path,
    source_relative: str,
    target_kind: str,
    source_version: str,
) -> str:
    raw = source.read_text(encoding="utf-8")
    digest = _file_digest(source)
    generated_header = (
        f"<!-- AI-SPECS-GENERATED source={source_relative} "
        f"version={source_version} sha256={digest} -->\n\n"
    )
    if target_kind == "agent-skills":
        metadata, body = _parse_frontmatter(raw, source_relative)
        return (
            "---\n"
            f"name: {metadata['name']}\n"
            f"description: {metadata['description']}\n"
            "---\n"
            f"{generated_header}"
            f"{body}"
        )
    if target_kind in {"custom-agents", "subagents"}:
        metadata, body = _parse_frontmatter(raw, source_relative)
        return (
            "---\n"
            f"name: {metadata['name']}\n"
            f"description: {metadata['description']}\n"
            "---\n"
            f"{generated_header}"
            f"{body}"
        )
    if target_kind == "prompt-files":
        return (
            "---\n"
            "description: Ejecuta el comando SDD canónico; las instrucciones autoritativas se mantienen en ai-specs.\n"
            "---\n"
            f"{generated_header}"
            f"Lee y sigue `{source_relative}` y la skill que este indica. "
            "No dupliques ni anules las instrucciones canónicas.\n"
        )
    raise ValidationError(f"Unsupported generated adapter kind: {target_kind}")


def expected_adapters(root: Path) -> dict[Path, str]:
    if not _inside(root, root / "ai-specs/sdd/registry.json"):
        raise ValidationError("Canonical registry resolves outside the workspace")
    for path in (root / "ai-specs").rglob("*"):
        if path.is_symlink() and not _inside(root, path):
            raise ValidationError(f"Canonical path resolves outside the workspace: {path.relative_to(root).as_posix()}")
    registry, schema_errors = _load_adapters(root)
    if schema_errors:
        raise ValidationError("Invalid SDD registry: " + "; ".join(schema_errors))
    source_version = registry["publisher"]["version"]
    expected: dict[Path, str] = {}
    for adapter in registry["adapters"]["targets"]:
        if adapter["mode"] == "direct-reference":
            source = root / adapter["source"]
            target = root / adapter["target"]
            if not _inside(root, source) or not _inside(root, target):
                raise ValidationError(f"Direct-reference adapter escapes workspace: {adapter['source']} -> {adapter['target']}")
            if not source.is_file() or not target.exists():
                raise ValidationError(f"Broken direct-reference adapter: {adapter['source']} -> {adapter['target']}")
            source_content = source.read_text(encoding="utf-8")
            if adapter["target"] not in source_content:
                raise ValidationError(f"Direct-reference source does not name canonical target: {adapter['source']}")
            continue
        for source in _expand_source(root, adapter["source"]):
            source_relative = source.relative_to(root).as_posix()
            if adapter["kind"] == "agent-skills":
                if not source.is_dir() or not (source / "SKILL.md").is_file():
                    raise ValidationError(f"Skill source must be a directory with SKILL.md: {source_relative}")
                skill_source = source / "SKILL.md"
                output = root / adapter["target"] / source.name / "SKILL.md"
                content = _generated_content(
                    skill_source,
                    skill_source.relative_to(root).as_posix(),
                    "agent-skills",
                    source_version,
                )
            elif source.is_file():
                suffix = ".prompt.md" if adapter["kind"] == "prompt-files" else ".md"
                output = root / adapter["target"] / f"{source.stem}{suffix}"
                content = _generated_content(
                    source,
                    source_relative,
                    adapter["kind"],
                    source_version,
                )
            else:
                raise ValidationError(f"Expected a file source for {adapter['kind']}: {source_relative}")
            if not _inside(root, output):
                raise ValidationError(f"Generated adapter target escapes workspace: {output}")
            if _has_symlink_component(root, output):
                raise ValidationError(f"Generated adapter target uses a symbolic link: {output.relative_to(root)}")
            existing = expected.get(output)
            if existing is not None and existing != content:
                raise ValidationError(f"Conflicting generated adapter definitions target {output.relative_to(root)}")
            expected[output] = content
    return expected


def check_adapters(root: Path) -> list[str]:
    errors: list[str] = []
    try:
        expected = expected_adapters(root)
    except ValidationError as error:
        return [str(error)]
    for output, content in expected.items():
        if not _inside(root, output):
            errors.append(f"Generated adapter resolves outside workspace: {output}")
            continue
        if not output.is_file():
            errors.append(f"Missing generated adapter: {output.relative_to(root).as_posix()}")
        elif "AI-SPECS-GENERATED" not in output.read_text(encoding="utf-8"):
            errors.append(f"Unmanaged adapter target: {output.relative_to(root).as_posix()}")
        elif output.read_text(encoding="utf-8") != content:
            errors.append(f"Generated adapter drift: {output.relative_to(root).as_posix()}")
    generated_roots = [".agents/skills", ".claude/skills", ".github/agents", ".claude/agents", ".github/prompts"]
    expected_paths = {path.resolve() for path in expected}
    for relative_root in generated_roots:
        directory = root / relative_root
        if not directory.is_dir():
            continue
        for path in directory.rglob("*"):
            is_generated_skill = relative_root.endswith("/skills") and path.name == "SKILL.md" and path.parent.name.startswith("sdd-")
            is_generated_file = path.is_file() and path.name.startswith("sdd-")
            if path.is_file() and (is_generated_skill or is_generated_file) and path.resolve() not in expected_paths:
                text = path.read_text(encoding="utf-8")
                if "AI-SPECS-GENERATED" in text:
                    errors.append(f"Stale generated adapter: {path.relative_to(root).as_posix()}")
    return errors


def sync_adapters(root: Path, write: bool) -> list[str]:
    expected = expected_adapters(root)
    errors: list[str] = []
    for output in expected:
        if not _inside(root, output):
            errors.append(f"Generated adapter resolves outside workspace: {output}")
            continue
        if output.exists():
            current = output.read_text(encoding="utf-8") if output.is_file() else ""
            if not output.is_file() or "AI-SPECS-GENERATED" not in current:
                errors.append(f"Refusing to overwrite unmanaged file: {output.relative_to(root).as_posix()}")
    if errors:
        return errors
    if not write:
        return [f"Would create/update generated adapter: {path.relative_to(root).as_posix()}" for path in expected]
    for output, content in expected.items():
        if output.is_file() and output.read_text(encoding="utf-8") == content:
            continue
        if write:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(content, encoding="utf-8", newline="\n")
    return errors


def _validate_traceability(root: Path, errors: list[str]) -> None:
    schema = _read_json(root / "ai-specs/sdd/schemas/traceability.schema.json")
    candidates = sorted((root / "ai-specs/.changes").rglob("traceability.json"))
    candidates.extend(sorted((root / "ai-specs/sdd/project").rglob("traceability.json")))
    for path in candidates:
        source = path.relative_to(root).as_posix()
        try:
            trace = _read_json(path)
        except ValidationError as error:
            errors.append(str(error))
            continue
        schema_errors = _validate_schema(trace, schema)
        errors.extend(f"{source}: {item}" for item in schema_errors)
        if schema_errors:
            continue
        ids: list[str] = []
        requirements = {item["id"] for item in trace.get("requirements", []) if "id" in item}
        for category in ("requirements", "specifications", "tasks", "tests"):
            ids.extend(item["id"] for item in trace.get(category, []) if "id" in item)
        if len(ids) != len(set(ids)):
            errors.append(f"{source}: duplicate traceability identifier")
        linked: set[str] = set()
        referenced: set[str] = set()
        for category in ("specifications", "tasks", "tests"):
            for item in trace.get(category, []):
                linked.update(item.get("requirementIds", []))
                referenced.update(item.get("requirementIds", []))
                target = item.get("path")
                if target:
                    resolved = (root / target).resolve()
                    if not _inside(root, resolved) or not resolved.exists():
                        errors.append(f"{source}: {item['id']} path is missing or escapes workspace: {target}")
        for requirement in referenced - requirements:
            errors.append(f"{source}: artifact references unknown requirement {requirement}")
        exceptions = _active_exception_ids(trace, source, errors)
        for requirement in requirements - linked:
            if requirement not in exceptions:
                errors.append(f"{source}: {requirement} has no specification/task/test link or approved exception")
        for item in trace.get("tasks", []):
            for dependency in item.get("dependsOn", []):
                if dependency not in {task["id"] for task in trace.get("tasks", [])}:
                    errors.append(f"{source}: task dependency does not resolve: {dependency}")
        _check_task_cycles(trace, source, errors)


def _active_exception_ids(
    trace: dict[str, Any],
    source: str,
    errors: list[str],
    today: date | None = None,
) -> set[str]:
    current_date = today or date.today()
    active: set[str] = set()
    for exception in trace.get("approvedExceptions", []):
        requirement_id = exception["requirementId"]
        try:
            expires_at = date.fromisoformat(exception["expiresAt"])
        except ValueError:
            errors.append(f"{source}: exception for {requirement_id} has an invalid expiry date")
            continue
        if expires_at < current_date:
            errors.append(f"{source}: exception for {requirement_id} expired on {expires_at.isoformat()}")
            continue
        active.add(requirement_id)
    return active


def _check_task_cycles(trace: dict[str, Any], source: str, errors: list[str]) -> None:
    dependencies = {
        task["id"]: task.get("dependsOn", [])
        for task in trace.get("tasks", [])
        if "id" in task
    }
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(task_id: str) -> None:
        if task_id in visiting:
            errors.append(f"{source}: cyclic task dependency at {task_id}")
            return
        if task_id in visited:
            return
        visiting.add(task_id)
        for dependency in dependencies.get(task_id, []):
            visit(dependency)
        visiting.remove(task_id)
        visited.add(task_id)

    for task_id in dependencies:
        visit(task_id)


def validate_sdd(root: Path, require_published: bool = True) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    ai_specs = root / "ai-specs"
    if not _inside(root, ai_specs):
        return ["Canonical ai-specs directory resolves outside the workspace"]
    for path in ai_specs.rglob("*"):
        if path.is_symlink() and not _inside(root, path):
            errors.append(f"Canonical path resolves outside the workspace: {path.relative_to(root).as_posix()}")
    if errors:
        return errors
    required_schemas = (
        "registry.schema.json",
        "agent.schema.json",
        "skill.schema.json",
        "command.schema.json",
        "traceability.schema.json",
        "workflow.schema.json",
        "migration-manifest.schema.json",
    )
    missing_schemas = [
        f"ai-specs/sdd/schemas/{name}"
        for name in required_schemas
        if not (root / "ai-specs/sdd/schemas" / name).is_file()
    ]
    if missing_schemas:
        return [f"Missing required schema: {path}" for path in missing_schemas]
    try:
        registry, registry_errors = _load_adapters(root)
    except ValidationError as error:
        return [str(error)]
    errors.extend(f"ai-specs/sdd/registry.json: {item}" for item in registry_errors)
    if registry_errors:
        return errors
    publisher = registry["publisher"]
    if require_published and publisher.get("releaseStatus") != "published":
        errors.append("Corporate publisher release is not published and approved")
    policy_review = publisher.get("policyReview", {})
    approver = policy_review.get("approver")
    evidence = policy_review.get("evidence")
    if require_published and (
        policy_review.get("status") != "approved"
        or not isinstance(approver, str)
        or not approver.strip()
        or not isinstance(evidence, str)
        or not evidence.strip()
    ):
        errors.append("Corporate policy review has no recorded approver and evidence")
    schema_dir = root / "ai-specs/sdd/schemas"
    for schema_path in sorted(schema_dir.glob("*.schema.json")):
        try:
            schema = _read_json(schema_path)
            if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
                errors.append(f"{schema_path.relative_to(root).as_posix()}: unsupported or missing JSON Schema dialect")
            if not isinstance(schema.get("type"), str):
                errors.append(f"{schema_path.relative_to(root).as_posix()}: schema has no root type")
            for pattern in _schema_patterns(schema):
                re.compile(pattern)
        except (ValidationError, re.error) as error:
            errors.append(str(error))
    for relative in registry.get("canonicalDirectories", []):
        if not (root / "ai-specs" / relative).is_dir():
            errors.append(f"Missing canonical directory: ai-specs/{relative}")
    for relative in (
        "ai-specs/.commands/standard-doc-ARQ.md",
        "ai-specs/.skills/standard-doc-ARQ/SKILL.md",
    ):
        if not (root / relative).is_file():
            errors.append(f"Missing required canonical file: {relative}")

    workflow_path = root / "ai-specs/sdd/workflows/lifecycle.json"
    try:
        workflow = _read_json(workflow_path)
        schema = _read_json(schema_dir / "workflow.schema.json")
        workflow_errors = _validate_schema(workflow, schema)
        errors.extend(f"ai-specs/sdd/workflows/lifecycle.json: {item}" for item in workflow_errors)
        if not workflow_errors:
            stage_ids = [item["id"] for item in workflow["stages"]]
            if stage_ids != WORKFLOW_STAGES:
                errors.append("Lifecycle workflow stages are missing, duplicated, or out of order")
            valid_states = set(stage_ids) | set(workflow["terminalStates"])
            for transition in workflow["transitions"]:
                if transition["from"] not in valid_states or transition["to"] not in valid_states:
                    errors.append(f"Invalid workflow transition: {transition}")
    except ValidationError as error:
        errors.append(str(error))

    corporate_policy = root / "ai-specs" / registry.get("layers", {}).get("corporate", {}).get("policy", "")
    if not corporate_policy.is_file():
        errors.append(f"Missing corporate policy: {corporate_policy.relative_to(root).as_posix()}")

    _check_markdown_contracts(root, errors)
    _check_links_and_secrets(root, errors)
    _validate_traceability(root, errors)
    errors.extend(check_adapters(root))
    return errors


def _schema_patterns(schema: Any) -> list[str]:
    found: list[str] = []
    if isinstance(schema, dict):
        if isinstance(schema.get("pattern"), str):
            found.append(schema["pattern"])
        for value in schema.values():
            found.extend(_schema_patterns(value))
    elif isinstance(schema, list):
        for value in schema:
            found.extend(_schema_patterns(value))
    return found


def initialize_project(template_root: Path, target_root: Path) -> list[str]:
    target_root = target_root.resolve()
    template = template_root / "ai-specs/sdd/templates/project"
    destination = target_root / "ai-specs/sdd/project"
    if not template.is_dir():
        raise ValidationError(f"Project template is missing: {template}")
    if not _inside(target_root, destination):
        raise ValidationError("Project initialization destination resolves outside target workspace")
    files = sorted(path for path in template.rglob("*") if path.is_file())
    conflicts: list[Path] = []
    to_copy: list[tuple[Path, Path]] = []
    for path in files:
        target = destination / path.relative_to(template)
        if not _inside(target_root, target):
            raise ValidationError(f"Initialization path resolves outside target workspace: {target}")
        if target.is_file():
            if target.read_bytes() != path.read_bytes():
                conflicts.append(target)
            continue
        if target.exists():
            conflicts.append(target)
            continue
        to_copy.append((path, target))
    if conflicts:
        raise ValidationError("Initialization has conflicting existing paths: " + ", ".join(path.as_posix() for path in conflicts))
    for path, target in to_copy:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
    return [
        f"Initialized {len(to_copy)} new template file(s); preserved {len(files) - len(to_copy)} matching file(s) in {destination.as_posix()}"
    ]


def _git_output(repository: Path, *arguments: str) -> bytes:
    try:
        result = subprocess.run(
            ["git", "-C", str(repository), *arguments],
            check=True,
            capture_output=True,
        )
    except FileNotFoundError as error:
        raise ValidationError("Git is required to distribute a pinned SDD snapshot") from error
    except subprocess.CalledProcessError as error:
        detail = error.stderr.decode("utf-8", errors="replace").strip()
        raise ValidationError(f"Git command failed: {detail or 'no error details'}") from error
    return result.stdout


def distribute_snapshot(source_root: Path, target_root: Path, ref: str) -> list[str]:
    source_root = source_root.resolve()
    target_root = target_root.resolve()
    if not ref or not re.fullmatch(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64}|v?\d+\.\d+\.\d+)", ref):
        raise ValidationError("Distribution ref must be a full Git commit SHA or a semantic-version tag")
    if _inside(source_root, target_root) or _inside(target_root, source_root):
        raise ValidationError("Source checkout and consumer project must be separate directories")

    try:
        repository_root = Path(
            _git_output(source_root, "rev-parse", "--show-toplevel").decode("utf-8").strip()
        ).resolve()
    except UnicodeDecodeError as error:
        raise ValidationError("Git returned an invalid repository path") from error
    if repository_root != source_root:
        raise ValidationError(f"Distribution source must be a Git repository root: {source_root}")

    try:
        commit = _git_output(
            source_root,
            "rev-parse",
            "--verify",
            "--end-of-options",
            f"{ref}^{{commit}}",
        ).decode("ascii").strip().lower()
    except UnicodeDecodeError as error:
        raise ValidationError("Git returned an invalid commit identifier") from error
    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", commit):
        raise ValidationError(f"Git ref did not resolve to a full commit SHA: {ref}")

    tree = _git_output(source_root, "ls-tree", "-rz", "--full-tree", commit, "--", "ai-specs")
    files: dict[str, bytes] = {}
    total_size = 0
    for entry in tree.split(b"\0"):
        if not entry:
            continue
        try:
            metadata, raw_path = entry.split(b"\t", 1)
            mode, object_type, object_id = metadata.decode("ascii").split()
            relative = raw_path.decode("utf-8")
        except (UnicodeDecodeError, ValueError) as error:
            raise ValidationError("Git tree contains an invalid ai-specs entry") from error
        path = PurePosixPath(relative)
        if (
            path.is_absolute()
            or "\\" in relative
            or not path.parts
            or path.parts[0] != "ai-specs"
            or ".." in path.parts
            or "." in path.parts
        ):
            raise ValidationError(f"Invalid canonical path in Git tree: {relative}")
        if mode not in {"100644", "100755"} or object_type != "blob":
            raise ValidationError(f"Distribution refuses non-regular canonical file: {relative}")
        if len(files) >= 2000:
            raise ValidationError("Canonical snapshot exceeds the 2,000-file limit")
        try:
            size = int(_git_output(source_root, "cat-file", "-s", object_id).decode("ascii").strip())
        except (UnicodeDecodeError, ValueError) as error:
            raise ValidationError(f"Git returned an invalid size for {relative}") from error
        if size > 5_000_000 or total_size + size > 50_000_000:
            raise ValidationError("Canonical snapshot exceeds the per-file or total size limit")
        content = _git_output(source_root, "cat-file", "blob", object_id)
        if len(content) != size:
            raise ValidationError(f"Git returned incomplete content for {relative}")
        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValidationError(f"Canonical snapshot must contain UTF-8 text only: {relative}") from error
        if any(pattern.search(line) for pattern in SECRET_PATTERNS for line in text.splitlines()):
            raise ValidationError(f"Canonical snapshot contains a possible secret: {relative}")
        files[relative] = content
        total_size += size

    registry_path = "ai-specs/sdd/registry.json"
    schema_path = "ai-specs/sdd/schemas/registry.schema.json"
    if registry_path not in files or schema_path not in files:
        raise ValidationError("Pinned snapshot is missing its SDD registry or registry schema")
    try:
        registry = json.loads(files[registry_path].decode("utf-8"))
        schema = json.loads(files[schema_path].decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ValidationError(f"Pinned snapshot has an invalid SDD registry: {error}") from error
    schema_errors = _validate_schema(registry, schema)
    if schema_errors:
        raise ValidationError("Pinned snapshot has an invalid SDD registry: " + "; ".join(schema_errors))
    version = registry["publisher"]["version"]
    if re.fullmatch(r"v?\d+\.\d+\.\d+", ref) and ref.removeprefix("v") != version:
        raise ValidationError(
            f"Version tag {ref} does not match registry publisher version {version}"
        )

    if target_root.exists() and not target_root.is_dir():
        raise ValidationError(f"Consumer project root is not a directory: {target_root}")
    planned: list[tuple[Path, bytes]] = []
    conflicts: list[str] = []
    for relative, content in sorted(files.items()):
        destination = target_root / Path(*PurePosixPath(relative).parts)
        if not _inside(target_root, destination) or _has_symlink_component(target_root, destination):
            raise ValidationError(f"Distribution target uses a symbolic link or escapes the project: {relative}")
        if destination.exists():
            if not destination.is_file() or destination.read_bytes() != content:
                conflicts.append(relative)
            continue
        planned.append((destination, content))
    if conflicts:
        raise ValidationError(
            "Pinned distribution has conflicting existing files; no files were written: "
            + ", ".join(conflicts)
        )

    target_root.mkdir(parents=True, exist_ok=True)
    created: list[Path] = []
    try:
        for destination, content in planned:
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("xb") as output:
                output.write(content)
            created.append(destination)
    except OSError as error:
        cleanup_errors: list[str] = []
        for path in reversed(created):
            try:
                path.unlink(missing_ok=True)
            except OSError as cleanup_error:
                cleanup_errors.append(f"{path}: {cleanup_error}")
        detail = f"Distribution failed and newly written files were rolled back: {error}"
        if cleanup_errors:
            detail += "; rollback errors: " + "; ".join(cleanup_errors)
        raise ValidationError(detail) from error

    return [
        f"Distributed ai-specs {version} from commit {commit}; "
        f"installed {len(planned)} new file(s) and preserved {len(files) - len(planned)} matching file(s). "
        f"Publisher status remains {registry['publisher']['releaseStatus']}."
    ]


def migration_inventory(root: Path) -> dict[str, Any]:
    candidates = [
        "AGENTS.md",
        "CLAUDE.md",
        "GEMINI.md",
        "codex.md",
        ".github/copilot-instructions.md",
        ".github/agents",
        ".github/prompts",
        ".claude/agents",
        ".claude/skills",
        ".cursor/rules",
        ".cursor/commands",
        ".agents/skills",
        "ai-specs/.agents",
        "ai-specs/.commands",
        "ai-specs/.skills",
    ]
    entries: list[dict[str, str]] = []
    for relative in candidates:
        path = root / relative
        if path.is_file():
            entries.append({"path": relative, "kind": "file", "decision": "review canonical source and references"})
        elif path.is_dir():
            files = sorted(item for item in path.rglob("*") if item.is_file())
            for item in files:
                entries.append(
                    {
                        "path": item.relative_to(root).as_posix(),
                        "kind": "file",
                        "decision": "classify as canonical, adapter, or project-specific before migration",
                    }
                )
    return {
        "schemaVersion": "1.0.0",
        "root": root.as_posix(),
        "mode": "read-only-inventory",
        "preservation": "No files are moved, deleted, or overwritten by this inventory.",
        "items": entries,
    }


def write_migration_inventory(root: Path) -> Path:
    root = root.resolve()
    destination = root / "ai-specs/sdd/migrations/migration-inventory.json"
    if not _inside(root, destination):
        raise ValidationError("Migration inventory destination resolves outside workspace")
    if destination.exists():
        raise ValidationError(f"Refusing to overwrite migration inventory: {destination.as_posix()}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(migration_inventory(root), indent=2) + "\n", encoding="utf-8")
    return destination


def apply_migration_manifest(root: Path, manifest_path: Path) -> list[str]:
    root = root.resolve()
    manifest_path = manifest_path if manifest_path.is_absolute() else root / manifest_path
    if not _inside(root, manifest_path) or _has_symlink_component(root, manifest_path):
        raise ValidationError("Migration manifest must be inside the workspace")
    manifest_path = manifest_path.resolve()
    manifest = _read_json(manifest_path)
    schema = _read_json(root / "ai-specs/sdd/schemas/migration-manifest.schema.json")
    schema_errors = _validate_schema(manifest, schema)
    if schema_errors:
        raise ValidationError("Invalid migration manifest: " + "; ".join(schema_errors))

    planned: list[tuple[Path, Path, bytes]] = []
    sources: set[Path] = set()
    targets: set[Path] = set()
    allowed_roots = ("ai-specs/.agents/", "ai-specs/.commands/", "ai-specs/.skills/", "ai-specs/specs/")
    for item in manifest["items"]:
        source_text = item["source"]
        target_text = item["target"]
        if "\\" in source_text or "\\" in target_text:
            raise ValidationError("Migration paths must use forward slashes")
        source_relative = PurePosixPath(source_text)
        target_relative = PurePosixPath(target_text)
        if source_relative.is_absolute() or ".." in source_relative.parts:
            raise ValidationError(f"Invalid migration source path: {source_text}")
        if target_relative.is_absolute() or ".." in target_relative.parts:
            raise ValidationError(f"Invalid migration target path: {target_text}")
        if not target_text.startswith(allowed_roots):
            raise ValidationError(f"Migration target is outside approved canonical namespaces: {target_text}")
        if Path(target_text).suffix.lower() != ".md":
            raise ValidationError(f"Only Markdown files may be migrated: {target_text}")

        source_candidate = root / Path(*source_relative.parts)
        if _has_symlink_component(root, source_candidate):
            raise ValidationError(f"Migration source must not be a symbolic link: {source_text}")
        source = source_candidate.resolve()
        target_candidate = root / Path(*target_relative.parts)
        if not _inside(root, source) or not _inside(root, target_candidate):
            raise ValidationError(f"Migration path escapes workspace: {source_text} -> {target_text}")
        if _has_symlink_component(root, target_candidate):
            raise ValidationError(f"Migration target must not use a symbolic link: {target_text}")
        target = target_candidate.resolve()
        allowed_namespaces = [
            root / "ai-specs/.agents",
            root / "ai-specs/.commands",
            root / "ai-specs/.skills",
            root / "ai-specs/specs",
        ]
        if not any(_inside(namespace, target) for namespace in allowed_namespaces):
            raise ValidationError(f"Migration target resolves outside approved canonical namespaces: {target_text}")
        if source in sources or target in targets:
            raise ValidationError(f"Duplicate migration source or target: {source_text} -> {target_text}")
        sources.add(source)
        targets.add(target)
        if source.is_symlink() or not source.is_file():
            raise ValidationError(f"Migration source must be a regular workspace file: {source_text}")
        if source.stat().st_size > 1_000_000:
            raise ValidationError(f"Migration source exceeds 1 MB: {source_text}")
        content = source.read_bytes()
        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValidationError(f"Migration source must be UTF-8 text: {source_text}") from error
        if hashlib.sha256(content).hexdigest() != item["sha256"]:
            raise ValidationError(f"Migration source changed since approval: {source_text}")
        if any(pattern.search(line) for line in text.splitlines() for pattern in SECRET_PATTERNS):
            raise ValidationError(f"Migration source contains a possible secret: {source_text}")
        if target.exists():
            raise ValidationError(f"Migration refuses to overwrite an existing target: {target_text}")
        planned.append((source, target, content))

    created: list[Path] = []
    try:
        for _, target, content in planned:
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as destination:
                created.append(target)
                destination.write(content)
    except OSError:
        for path in created:
            path.unlink(missing_ok=True)
        raise
    return [
        f"Migration {manifest['migrationId']} copied {len(planned)} approved file(s); original sources were preserved."
    ]


def _print_result(title: str, errors: list[str]) -> int:
    if errors:
        print(f"{title} failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"{title} passed.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manage canonical AI Specs and SDD assets.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "sync-adapters", "migrate", "distribute"):
        command = subparsers.add_parser(name)
        command.add_argument("--root", type=Path, default=Path.cwd())
        if name == "validate":
            command.add_argument(
                "--structural-only",
                action="store_true",
                help="Skip the corporate publication gate; does not certify governance approval.",
            )
        if name == "sync-adapters":
            command.add_argument("--write", action="store_true", help="Create/update only marked generated files.")
            command.add_argument("--check", action="store_true", help="Check outputs without writing (default).")
        if name == "migrate":
            command.add_argument("--write-inventory", action="store_true", help="Write a new inventory manifest; never moves source files.")
            command.add_argument("--apply-manifest", type=Path, help="Apply a reviewed, approved, hash-pinned copy manifest.")
        if name == "distribute":
            command.add_argument("--ref", required=True, help="Full Git commit SHA or matching semantic-version tag.")
            command.add_argument("--target", type=Path, required=True, help="Consumer project root.")
    init_parser = subparsers.add_parser("init")
    init_parser.add_argument("--target", type=Path, required=True)

    args = parser.parse_args(argv)
    try:
        if args.command == "validate":
            result = _print_result(
                "SDD structural validation" if args.structural_only else "SDD validation",
                validate_sdd(args.root, require_published=not args.structural_only),
            )
            if result == 0 and args.structural_only:
                print("Warning: corporate publication and approval gate was not evaluated.")
            return result
        if args.command == "sync-adapters":
            if args.write:
                result = sync_adapters(args.root.resolve(), write=True)
                return _print_result("Adapter generation", result)
            return _print_result("Adapter check", check_adapters(args.root.resolve()))
        if args.command == "init":
            messages = initialize_project(Path(__file__).resolve().parents[3], args.target.resolve())
            print("\n".join(messages))
            return 0
        if args.command == "distribute":
            messages = distribute_snapshot(args.root.resolve(), args.target.resolve(), args.ref)
            print("\n".join(messages))
            return 0
        if args.command == "migrate":
            if args.apply_manifest:
                messages = apply_migration_manifest(args.root.resolve(), args.apply_manifest)
                print("\n".join(messages))
                return 0
            inventory = migration_inventory(args.root.resolve())
            if args.write_inventory:
                path = write_migration_inventory(args.root.resolve())
                print(f"Read-only migration inventory saved to {path.as_posix()}")
            else:
                print(json.dumps(inventory, indent=2))
            return 0
    except (OSError, ValidationError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
