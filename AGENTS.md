# Project agent memory

This file is the project's committed home for project-intrinsic agent knowledge: build, test, release, architecture, and sharp-edge notes that should travel with the code.

- Add durable project-specific notes here as they are discovered through real work.
- Static site, no framework/backend/database. Species content lives in `data/species.json` (single source of truth); page shell lives in `templates/layout.html`; static-page bodies live in `content/*.html`. All committed `index.html`/`about.html`/`conservation.html`/`contact.html`/`species/*.html` are **generated output** — after editing any of the three sources above, regenerate with `python3 scripts/build.py` (stdlib-only) and commit the result. See `README.md` for the full file map and editing workflow.
- Visitor-info facts the site cannot independently verify (hours, admission pricing, phone number, exact map pin) are intentionally flagged in `about.html`/`contact.html` via `.verify-notice` blocks rather than stated as fact — preserve that framing rather than "fixing" it into confident claims.

## Maintaining this file

Keep this file for knowledge useful to almost every future agent session in this project.
Do not repeat what the codebase already shows; point to the authoritative file or command instead.
Prefer rewriting or pruning existing entries over appending new ones.
When updating this file, preserve this bar for all agents and keep entries concise.
