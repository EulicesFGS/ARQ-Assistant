---
name: archimate-views
description: Assemble typed ArchiMate elements and relationships into a scoped view or diagram.
---

# ArchiMate View Construction

Determine the question the view must answer and its scope. Select only the element groups and relationships needed. For large systems, split views by concern instead of forcing every concept onto one canvas.

Use the `archimate-elements` and `archimate-relationships` skills to type nodes and connections. Keep element identity stable across views and distinguish a reused element from separate elements that happen to share a label.

Preserve ArchiMate element types and relationship names. Use official notation only when the selected diagramming format or tool supports it; otherwise label types and edges explicitly and describe the result as an ArchiMate-informed view, not a validated exchange model. Keep scope, assumptions, evidence, and any legend close to the diagram.

When no output format is specified, ask only if the choice materially changes the deliverable. Otherwise provide a compact element/relationship inventory and an editable format supported in the current environment. Do not invent layer membership, endpoint validity, deployment details, or implementation state.
