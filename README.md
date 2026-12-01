# claude-code-skills

A small collection of [Claude Code](https://docs.claude.com/en/docs/claude-code) skills and personalisation templates that I wrote for my own work and use every day. Each skill is a plain folder with a `SKILL.md` file (the Agent Skills format), so you can drop it into `~/.claude/skills/` and Claude Code picks it up automatically.

The main piece is **tube-farsi**, a complete workflow for running a faceless Persian explainer channel on YouTube: idea selection, titles, thumbnails, scripts in a natural spoken Persian voice, YouTube policy checks, an edit template, a PDF "video package", and a free local production pipeline (Pillow + ffmpeg) that renders Persian text correctly. The rest is smaller: an LLM-wiki skill for Obsidian vaults, a project-switch slash command, and a `CLAUDE.md` template with the token-saving and session-handoff rules I rely on.

## What's inside

| Path | Type | What it does |
|---|---|---|
| [`skills/tube-farsi/`](skills/tube-farsi/) | Skill | Persian explainer YouTube channel workflow (Chizomiz-style): Popular-wall idea source with outlier check, title rules from 935 analysed titles, thumbnail template, narrator voice and 14-20 min script timeline with a fact sheet, YouTube policy checklist, viral patterns, channel setup, edit palette and scene codes, PDF package builder, and Persian video tools. Rule text is in Persian. |
| [`skills/wiki/`](skills/wiki/) | Skill | Maintains a per-project LLM wiki in an Obsidian vault (Andrej Karpathy's "LLM Wiki" idea): `/wiki ingest`, `query`, `save` and `lint`, with sourced pages, an index and a log. |
| [`commands/project-switch.example.md`](commands/project-switch.example.md) | Slash command example | One command per project in a multi-project vault: loads only that project's `CLAUDE.md`, `MEMORY.md` and latest handoff, plus an optional "start menu" pattern. |
| [`templates/CLAUDE.md.example`](templates/CLAUDE.md.example) | Template | An anonymised global `CLAUDE.md`: short-reply style, search-before-read and other token-discipline rules, a session handoff format, model routing, effort selection for subagents, and a tool-router pattern. |

## Install

Skills live in either of two places:

- **Personal (all projects):** `~/.claude/skills/<skill-name>/`
- **Project only:** `<your-project>/.claude/skills/<skill-name>/`

Copy the folder, keeping its name:

```bash
git clone https://github.com/morpheusadam/claude-code-skills.git
cp -r claude-code-skills/skills/tube-farsi ~/.claude/skills/
cp -r claude-code-skills/skills/wiki ~/.claude/skills/
```

On Windows (PowerShell):

```powershell
Copy-Item -Recurse claude-code-skills\skills\tube-farsi "$HOME\.claude\skills\"
Copy-Item -Recurse claude-code-skills\skills\wiki "$HOME\.claude\skills\"
```

Start a new Claude Code session; the skills load by their `description`, or you can ask for one by name.

For the extras:

- **Slash command:** copy `commands/project-switch.example.md` to `<vault>/.claude/commands/<short-name>.md`, fill in the placeholders, and run `/<short-name>`.
- **CLAUDE.md template:** copy the parts you want into `~/.claude/CLAUDE.md` (global) or a project's `CLAUDE.md`. Keep it short; it is read on every turn.
- **wiki skill:** fill in the "Project map" table in `skills/wiki/SKILL.md` with your own vault folders.

## tube-farsi requirements

The rules and templates are plain Markdown and need nothing. The two helper scripts in `skills/tube-farsi/scripts/` need:

| Need | Used by | Notes |
|---|---|---|
| Python 3.10+ | both scripts | Run with `python -X utf8 ...` (not `-I`, which hides `--user` packages). |
| `pillow`, `arabic-reshaper`, `python-bidi` | `fa_video.py` | `pip install --user pillow arabic-reshaper python-bidi`. Shapes Persian text for Pillow. |
| ffmpeg with libass (and ffprobe) | `fa_video.py` | On `PATH`, or set `FFMPEG=/path/to/ffmpeg`. Used for loudness normalisation, ASS subtitles and H.264/AAC rendering. |
| Microsoft Edge, Google Chrome or Chromium | `package_pdf.py` | Headless `--print-to-pdf`. Auto-detected; override with `PDF_BROWSER=/path/to/browser`. |
| Vazirmatn fonts | both | Bundled in `assets/fonts/` (SIL OFL 1.1). Override with `FA_FONTS_DIR`. |
| `pymupdf` (optional) | PDF checks | To render PDF pages to PNG for a visual check. |
| `yt-dlp` (optional) | research steps | Free title/view data for the idea and title research described in the references. |
| Piper TTS (optional) | voice backup | `fa_IR` voices from `rhasspy/piper-voices`; text-prep rules are in `references/production-pipeline.md`. |

Quick check:

```bash
cd ~/.claude/skills/tube-farsi/scripts
python -X utf8 fa_video.py card "سلام دنیا" card.png 1280x720
python -X utf8 package_pdf.py "/path/to/package.md" --html-only
```

The scripts were tested on Windows 11. They use only portable paths and environment variables, but the macOS and Linux paths have not been run.

The skill also points to the optional [youtube-agent](https://github.com/jakeschincariol/youtube-agent-skill) plugin for English helper workflows; tube-farsi's own rules take priority over it.

## Related

- [claude-code-router-hooks](https://github.com/morpheusadam/claude-code-router-hooks): the token-saving half of this setup. Two `UserPromptSubmit` hooks: one tags heavy prompts so the main session hands the hard part to a stronger model, the other warns when the context passes a size limit and triggers the session handoff described in `templates/CLAUDE.md.example`.

## License

MIT, see [LICENSE](LICENSE). The Vazirmatn font files in `skills/tube-farsi/assets/fonts/` are by the Vazirmatn Project Authors and are licensed under the [SIL Open Font License 1.1](skills/tube-farsi/assets/fonts/OFL.txt).

Chizomiz and other channels named in the tube-farsi references are public YouTube channels used only as style and data references; this project is not affiliated with them.
