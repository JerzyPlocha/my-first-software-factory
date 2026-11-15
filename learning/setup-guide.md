# Setup guide

Recreate the whole environment on a Mac from zero. Each part ends with a check.
Related: [troubleshooting.md](troubleshooting.md) · [tips-and-shortcuts.md](tips-and-shortcuts.md)

## setup-1 · Tools
- Homebrew, then `brew install just gh node`.
- uv (Python packaging): see docs.astral.sh/uv.
- Pi: `npm install -g --ignore-scripts @earendil-works/pi-coding-agent`.
- **Check**: `just --version`, `gh --version`, `uv --version`, `pi --version`.

## setup-2 · Project repository
- Clone the project, then recreate the read-only reference at its pinned commit:
  `git clone https://github.com/disler/super-simple-software-factory reference/sssf && git -C reference/sssf checkout de31374`
- The root `.gitignore` already ignores `reference/`, `logs/`, `.factory/`, `.venv/`, `__pycache__/`, `.idea/`, `*.iml`, `.DS_Store` and secret files.
- **Check**: `find . -name .git -prune` lists only `./.git` and `./reference/sssf/.git`.

## setup-3 · Safety rails
- `.claude/settings.json` and `.claude/hooks/block-git-writes.sh` block git commits and history changes in assistant sessions.
- **Check**: an assistant's attempt to commit is blocked with "commits and history changes are done by Jurek manually".

## setup-4 · GitHub
- `gh auth login` (GitHub.com, HTTPS, log Git in with the GitHub account, browser login).
- **Check**: `gh auth status` shows the account.

## setup-5 · OpenRouter
- Sign up (GitHub sign-in), turn on two-step verification.
- Buy prepaid credit (for example $10); leave auto top-up off.
- On the computer that will use it, create a key with its own credit limit; copy it once.
- **Check**: the Credits page shows the balance.

## setup-6 · Pi with OpenRouter
- `pi auth login openrouter --api-key` and paste the key when asked.
- Create Pi's custom model file, which SSSF expects: a file `~/.pi/agent/models.json` containing `{"providers": {}}`.
- **Check**: `pi auth check --provider openrouter` prints `ready`;
  `pi --list-models gemini-3.6-flash` lists `openrouter google/gemini-3.6-flash`;
  [tip-1](tips-and-shortcuts.md#tip-1) prints `ready` and the call appears on OpenRouter's Logs page.

## setup-7 · SSSF demo in a scratch repository
- `mkdir -p ~/dev/sssf-demo/.claude/skills && cd ~/dev/sssf-demo && git init -b main`
- `cp -r ~/dev/my-first-software-factory/reference/sssf/.claude/skills/sssf .claude/skills/ && uv run .claude/skills/sssf/scripts/install.py`
- `git add -A && git commit -m "init" && just demo && just sessions`
- No environment file is needed: Pi already holds the key.
- **Check**: `just sessions` shows both demo runs as `success`.

## setup-8 · IntelliJ
- Settings → Version Control → Directory Mappings: only `<Project>` mapped to Git.
- **Check**: diffs open in the Commit window.
