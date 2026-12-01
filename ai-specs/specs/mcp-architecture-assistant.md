# MCP Architecture Assistant Specification

## Purpose

Expose the canonical AI specifications, agent profiles, reusable commands, and change plans in `ai-specs` through an MCP server. The connected model performs reasoning and drafting; the server provides bounded tools and resources and does not autonomously make decisions or change infrastructure.

## Runtime and access boundaries

- Python 3.11 or later with FastMCP from the MCP Python SDK 1.x line.
- SSE transport on port 8000, configurable through `MCP_PORT`.
- `MCP_WORKSPACE_ROOT` defines the workspace root.
- The server listens inside the container; publish the host port on loopback by default.
- Resolve paths before reading or writing and reject access outside the workspace.
- Keep canonical specification reads allowlisted. Change-plan writes are restricted to `ai-specs/changes`.
- Bound read and write sizes. Do not overwrite existing plans unless explicitly requested.

## Tools

| Tool | Purpose |
| --- | --- |
| `list_ai_specs` | List canonical specifications, agent profiles, commands, and change plans. |
| `read_specification` | Read one allowlisted document from `ai-specs/specs`. |
| `read_agent_definition` | Read one profile from `ai-specs/.agents`. |
| `read_reusable_command` | Read one command from `ai-specs/.commands`. |
| `read_skill_definition` | Read the main `SKILL.md` file from `ai-specs/.skills`. |
| `search_context` | Search canonical specification sections and return source snippets. |
| `save_change_plan` | Save a reviewable Markdown plan only in `ai-specs/.changes`. |
| `validate_ai_specs` | Check required canonical files and local Markdown links. |
| `read_local_requirements` | Read a text file within the workspace. |
| `save_markdown_file` | Save Markdown within the workspace without accidental overwrite. |
| `validate_mermaid_structure` | Perform lightweight structural checks on Mermaid blocks. |
| `resolve_project` | Resolve a project directory or detect one unambiguous project. |
| `list_project_context` | List evidence files inside the selected project's `contexto/` directory. |
| `read_docx_text` | Extract paragraphs and tables from a DOCX file. |
| `read_pptx_text` | Extract slide and table text from a PPTX file. |
| `read_project_image` | Return an image from the selected workspace for visual inspection. |
| `save_architecture_document` | Generate and verify a DOCX architecture document from the institutional template. |

Spanish compatibility aliases are available for the local read, Markdown save, and Mermaid validation tools.

## Resources and prompts

- `ai-specs://catalog` provides a read-only catalog snapshot.
- `ai-specs://specs/{name}` provides one allowlisted specification.
- `plan_change` guides requirement analysis and saving a reviewable draft plan.
- `review_ai_specs` guides a read-only documentation review.

## Workflow

1. List canonical sources and locate the user-provided requirement.
2. Search relevant context and read the authoritative files from `ai-specs`.
3. Draft the requested analysis, distinguishing evidence from inference.
4. Save a plan only under `ai-specs/.changes` and retain human review before implementation.
5. Run static validation and report its limitations.

For architecture-document generation, resolve the selected project, list only its
`contexto/` files, extract text from supported DOCX/PPTX sources, and save the completed
document using a mechanism that preserves the official template and complies with the
[iteration and document-control rules](architecture-solution-document-specification.md#iteraciones-y-controles-del-documento).
If no project is specified, resolve it only when there is exactly one non-placeholder
project directory.

## Validation limitations

- Context search is lexical and local; it does not use embeddings.
- Mermaid checks are structural and do not render diagrams.
- Static documentation validation checks paths, not business meaning or architectural correctness.
- `save_architecture_document` currently replaces the template body and does not
  preserve its document-control tables or archive the previous output under
  `outputs/proyectos/<proyecto>/versiones/`. Do not use it for the compliant
  document-generation workflow until those limitations are addressed.
- The server does not call an LLM or perform autonomous code changes.
