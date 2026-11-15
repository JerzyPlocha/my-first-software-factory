# Troubleshooting

Problems met in this project: what they looked like, why they happened, and the fix.
Learning files: [curriculum](curriculum.md) · [fundamentals](software-factory-fundamentals.md) · [lessons and mistakes](lessons-learned.md) · [decisions and journal](decision-log.md) · [setup and recipe](setup-guide.md) · [tips](tips-and-shortcuts.md) · [troubleshooting](troubleshooting.md) · [self-check](self-check-questions.md) · [SSSF README po polsku](README-translated.md)

| Id | Symptom | Cause | Fix |
|---|---|---|---|
| <a id="problem-1"></a>problem-1 | SSSF run fails in 0 s: `[Errno 2] No such file or directory: '/Users/jp/.pi/agent/models.json'` | SSSF looks up the model's context window in Pi's custom model file and assumes it exists; Pi creates it only for custom models | Create a valid, empty file: `{"providers": {}}`. Pi behaves as before; SSSF falls back to Pi's built-in model list |
| <a id="problem-2"></a>problem-2 | IntelliJ diff shows "Cannot get content from this revision" | IntelliJ still maps subfolders as separate git roots after their `.git` folders moved | Settings → Version Control → Directory Mappings: remove the subfolder rows, keep `<Project>` |
| <a id="problem-3"></a>problem-3 | "Blocked: commits and history changes are done by Jurek manually" on a harmless command | The safety hook matches `git` followed by words like commit or tag anywhere in the command, even in echoed text or flags such as `--abbrev-commit` | Rephrase the command without those words |
| <a id="problem-4"></a>problem-4 | "BLOCKED: Access to .env files containing sensitive data is prohibited" | A user-level hook blocks any command that mentions environment files | Leave those files to the human; search with other words |
| <a id="problem-5"></a>problem-5 | `pi auth check --provider openrouter` prints `not_ready` | The key was only exported in one terminal, or never saved | `pi auth login openrouter --api-key` |
| <a id="problem-6"></a>problem-6 | `pi --list-models` says "No models available" | No provider is logged in yet | Save a key first ([problem-5](#problem-5)) |
| <a id="problem-7"></a>problem-7 | A moved project's old folder reappears with only `.idea/workspace.xml` | IntelliJ (or a running Claude session) kept writing to the old path | Close IDE windows and sessions before moving; delete the leftover afterwards |
| <a id="problem-8"></a>problem-8 | A folder appears as a broken link on GitHub | A nested repository (its own `.git`) was added as a pointer, not as files | Move the nested project out, or ignore it |
| <a id="problem-9"></a>problem-9 | Diagram text reads like `<b>Input text</b><br>A sequence…` | draw.io stores formatted labels as HTML | Contract rule 7: formatting is ignored, `<br>` is a line break |
| <a id="problem-10"></a>problem-10 | A `.drawio` file looks like random characters | draw.io saved it compressed | Turn compression off in draw.io's file properties and save again |
| <a id="problem-11"></a>problem-11 | `git init -b main` warns "re-init: ignored --initial-branch=main" | The repository already existed | Harmless; check the branch with `git branch --show-current` |
| <a id="problem-12"></a>problem-12 | IntelliJ's commit box shows an old message, such as "Outlined ROADMAP.md draft" | A remembered message from the old repository | Overwrite it |
| <a id="problem-13"></a>problem-13 | A generated diagram has an arrow running through an unrelated box | Straight lines between box centres cross other boxes | Move the arrow's start or end point, or route it around with waypoints; check with a layout script |
| <a id="problem-14"></a>problem-14 | Claude Code says `No commands match "/sssf"` | The skill folder `.claude/skills/sssf/` isn't in the project, or it was copied after the session started; skills are read at session start | Copy the skill in, then start a new `claude` session in that folder ([setup-9](setup-guide.md#setup-9-3)) |
| <a id="problem-15"></a>problem-15 | After switching back to `main`, files look reverted to an older version | The newer changes were merged on GitHub (for example through a pull request), but the local `main` hasn't pulled them yet | `git pull` on `main`; set aside uncommitted changes first with `git stash` if git refuses |
| <a id="problem-16"></a>problem-16 | Claude Code refuses a command: "could not be checked for dangerous rm operations" | Its safety check can't parse commands with nested `$( … )` or complex quoting | Split the command into simpler ones |
