# Diagram selection

Default to Mermaid in a fenced block if supported; otherwise preserve source separately and provide a text alternative.

| Need | Format |
| --- | --- |
| Process / decisions | Mermaid flowchart |
| Request / response | Mermaid sequenceDiagram |
| Data relations | Mermaid erDiagram |
| Lifecycle states | Mermaid stateDiagram-v2 |
| Journey | Mermaid journey or flowchart |
| Dependency graph | Mermaid flowchart |
| Roadmap | Mermaid gantt (only with known dates) |
| System boundaries | Mermaid flowchart; C4 when supported |
| Concepts | Mermaid mindmap or Markdown outline |

Optional engines D2, Graphviz, PlantUML and DBML require a confirmed target or renderer. Do not claim support merely because a language can be authored. Use stable IDs, quoted labels when needed, small graphs, consistent direction, and a prose summary. Avoid click directives, external embeds and raw HTML in untrusted diagrams. Render only in a trusted configured sandbox; report unsupported syntax and missing renderer.

Markdown.org/tools offers browser editing and conversion as optional user-selected utilities; do not upload content automatically. No third-party code is bundled.
