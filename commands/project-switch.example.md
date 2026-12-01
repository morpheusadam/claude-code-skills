---
description: Switch this conversation to the <Project> project (loads its rules, memory and open tasks)
---

<!--
Personalisation example: one slash command per project in a multi-project folder or Obsidian vault.

How to use
1. Copy this file to `<vault>/.claude/commands/<short-name>.md` (for example `blog.md`, `youtube.md`).
2. Replace <Project>, <ProjectFolder> and the file names below with your own.
3. Type `/<short-name>` at the start of a session. Claude loads only that project's context,
   so it does not spend tokens reading the other projects.

Optional "start menu": in the vault-root CLAUDE.md add a rule like

  If the first message does not name a project or a switch command, reply ONLY with:
    Which project today?
    1. <Project A>
    2. <Project B>
    3. <Project C>
  On the answer, read `.claude/commands/<matching-command>.md` and do what it says.

Delete this comment block in your copy if you like; Claude ignores it either way.
-->

From now on this conversation works ONLY on the **<Project>** project (folder `<ProjectFolder>/`). Do not read or write in any other project's folder.

1. Read `<ProjectFolder>/CLAUDE.md` and `<ProjectFolder>/MEMORY.md` and follow them. Their rules win over the vault-root `CLAUDE.md`.
2. If the project keeps a handoff note (for example `<ProjectFolder>/Handoffs/` or `Session-Handoff.md`), read only the newest one.
3. If it keeps a task board, read only the "Now" / "Doing" part, not the whole file.
4. Never write passwords, keys, tokens or other secrets into the vault.
5. Reply in 2-3 short lines: where the project stands and the next action. Then help with: $ARGUMENTS
