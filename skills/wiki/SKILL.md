---
name: wiki
description: Maintain the current project's LLM wiki in an Obsidian vault (Karpathy "LLM Wiki" pattern). Use for "/wiki ingest" (turn sources in the project inbox into linked, sourced wiki pages), "/wiki query" (answer only from the wiki), "/wiki save" (keep an answer as a page), "/wiki lint" (dead links, orphans, missing metadata), or when the user says "add this to the wiki", "what does the wiki say about X".
---

# Project wiki

Each project in the vault has its own wiki. Work on exactly one project's wiki per run, and never write outside that project's folder.

## Project map
Fill this table once for your vault (one row per project). Paths are relative to the vault root.

| Project | Wiki folder | Index | Log | Inbox (raw sources) | Raw archive |
|---|---|---|---|---|---|
| `<Project>` | `<Project>/wiki/` | `<Project>/wiki/index.md` | `<Project>/wiki/log.md` | `<Project>/inbox/` | `<Project>/wiki/_raw/` |
| `<OtherProject>` | `<OtherProject>/wiki/` | `<OtherProject>/wiki/index.md` | `<OtherProject>/wiki/log.md` | `<OtherProject>/inbox/` (create on first use) | `<OtherProject>/inbox/_processed/` |

Pick the project from the user's words, the open project, or the files in play. If unclear, ask. If a project has its own `CLAUDE.md` or operating rules, they win over this skill; never touch folders that project marks as read-only (evidence, exports, archives).

## Page format
- One topic per page, file name = page title. Obsidian `[[wikilinks]]` only.
- Frontmatter: `type` (source | concept | entity | question | analysis), `project`, `created`, `updated`, `sources` (list of links to source pages or URLs).
- Every factual claim cites a source next to it (link + date). Conflicting or weak evidence stays visible, marked ⚠️.
- Link each new page from the index and from at least one related page.

## Commands
**ingest** — For each file in the inbox: read it fully; write one `type: source` page summarising it (what, who, date, key claims, link to the archived original); create or update concept/entity pages with the new facts and citations; update the index; append one line per source to the log (`- YYYY-MM-DD — ingested <source> → [[pages]]`); move the original, unchanged, into the raw archive. Show the user the list of pages created/changed at the end.

**query** — Read the index first, then only the relevant pages. Answer with `[[links]]` to the pages used. Read-only: do not write anything. If the wiki lacks the answer, say so and suggest what to ingest.

**save** — Only when the user asks: store the last answer as a `type: question` or `analysis` page, link it from the index, add a log line.

**lint** — Report: dead wikilinks, orphan pages (no inbound links and not in the index), pages missing frontmatter fields, claims without sources, empty sections, index entries pointing to missing pages. Fix only after the user approves the list; log the fix.

## Rules
- Read a page right before editing it; make targeted edits, never rewrite whole pages.
- No secrets in the wiki. Raw originals are never edited.
- Reply to the user in their language (set your default in `CLAUDE.md`).
