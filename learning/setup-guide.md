# Setup guide

Recreate the whole environment on a Mac from zero. Each part ends with a check.
Learning files: [curriculum](curriculum.md) · [fundamentals](software-factory-fundamentals.md) · [lessons and mistakes](lessons-learned.md) · [decisions and journal](decision-log.md) · [setup and recipe](setup-guide.md) · [tips](tips-and-shortcuts.md) · [troubleshooting](troubleshooting.md) · [self-check](self-check-questions.md) · [SSSF README po polsku](README-translated.md)

## <a id="setup-1"></a>setup-1 · Tools
- Homebrew, then `brew install just gh node`.
- uv (Python packaging): see docs.astral.sh/uv.
- Pi: `npm install -g --ignore-scripts @earendil-works/pi-coding-agent`.
- **Check**: `just --version`, `gh --version`, `uv --version`, `pi --version`.

## <a id="setup-2"></a>setup-2 · Project repository
- Clone the project, then recreate the read-only reference at its pinned commit:
  `git clone https://github.com/disler/super-simple-software-factory reference/sssf && git -C reference/sssf checkout de31374`
- The root `.gitignore` already ignores `reference/`, `logs/`, `.factory/`, `.venv/`, `__pycache__/`, `.idea/`, `*.iml`, `.DS_Store` and secret files.
- **Check**: `find . -name .git -prune` lists only `./.git` and `./reference/sssf/.git`.

## <a id="setup-3"></a>setup-3 · Safety rails
- `.claude/settings.json` and `.claude/hooks/block-git-writes.sh` block git commits and history changes in assistant sessions.
- **Check**: an assistant's attempt to commit is blocked with "commits and history changes are done by Jurek manually".

## <a id="setup-4"></a>setup-4 · GitHub
- `gh auth login` (GitHub.com, HTTPS, log Git in with the GitHub account, browser login).
- **Check**: `gh auth status` shows the account.

## <a id="setup-5"></a>setup-5 · OpenRouter
- Sign up (GitHub sign-in), turn on two-step verification.
- Buy prepaid credit (for example $10); leave auto top-up off.
- On the computer that will use it, create a key with its own credit limit; copy it once.
- **Check**: the Credits page shows the balance.

## <a id="setup-6"></a>setup-6 · Pi with OpenRouter
- `pi auth login openrouter --api-key` and paste the key when asked.
- Create Pi's custom model file, which SSSF expects: a file `~/.pi/agent/models.json` containing `{"providers": {}}`.
- **Check**: `pi auth check --provider openrouter` prints `ready`;
  `pi --list-models gemini-3.6-flash` lists `openrouter google/gemini-3.6-flash`;
  [tip-1](tips-and-shortcuts.md#tip-1) prints `ready` and the call appears on OpenRouter's Logs page.

## <a id="setup-7"></a>setup-7 · SSSF demo in a scratch repository (optional; the real use is [setup-9](#setup-9))
- `mkdir -p ~/dev/sssf-demo/.claude/skills && cd ~/dev/sssf-demo && git init -b main`
- `cp -r ~/dev/my-first-software-factory/reference/sssf/.claude/skills/sssf .claude/skills/ && uv run .claude/skills/sssf/scripts/install.py`
- `git add -A && git commit -m "init" && just demo && just sessions`
- No environment file is needed: Pi already holds the key.
- **Check**: `just sessions` shows both demo runs as `success`.

## <a id="setup-8"></a>setup-8 · IntelliJ
- Settings → Version Control → Directory Mappings: only `<Project>` mapped to Git.
- **Check**: diffs open in the Commit window.

## <a id="setup-9"></a>setup-9 · A new application with SSSF: the repeatable recipe
One-time setup is [setup-1](#setup-1) to [setup-6](#setup-6). Per application there are six steps; only the first is
real work. Why this order: [lesson-14](lessons-learned.md#lesson-14) (vanilla before custom) and
[lesson-17](lessons-learned.md#lesson-17) (tests are the steering wheel). This recipe built the mapper in one run:
$0.74, about 5 minutes ([journal, 2026-11-15](decision-log.md#journal)).

1. <a id="setup-9-1"></a>**Spec**, in this repository: a folder with `AGENTS.md` (what it is, scope, protected paths,
   where agents may write, budget), needs with acceptance criteria, `pyproject.toml` with the test tools, acceptance
   tests (scenarios, steps, fixtures), and a `.gitignore` that includes `*.egg-info/` ([mistake-14](lessons-learned.md#mistake-14)).
   **Check**: `uv sync && uv run pytest -q` shows every test failing. Commit and tag it ([tip-13](tips-and-shortcuts.md#tip-13)).
2. <a id="setup-9-2"></a>**Workspace**, outside this repository ([decision-15](decision-log.md#decision-15)):
   `git archive <tag> <folder> | tar -x -C <workspace> --strip-components=1` ([tip-24](tips-and-shortcuts.md#tip-24)), then
   `cd <workspace> && git init -b main && mkdir -p .claude/skills && cp -r ~/dev/my-first-software-factory/reference/sssf/.claude/skills/sssf .claude/skills/ && git add -A && git commit -m "spec <tag> and SSSF skill"`.
3. <a id="setup-9-3"></a>**Install**: start a new `claude` session in the workspace ([problem-14](troubleshooting.md#problem-14)),
   type `/sssf install`, skip its environment-file step ([mistake-10](lessons-learned.md#mistake-10)), then ask for four adjustments
   ([decision-20](decision-log.md#decision-20)):
   - the real test command in `adws/adw_modules/quality.py`: `["uv", "run", "pytest", "-q"]` ([readme-11](README-translated.md#readme-11));
   - no per-agent `model:` lines in the roster, so one key is enough ([readme-15](README-translated.md#readme-15));
   - your spec files and tests added to `protected_files` ([lesson-15](lessons-learned.md#lesson-15));
   - the planner's `writes` narrowed to `specs/plans/`, with its prompts saving the plan copy there.

   Commit.
4. <a id="setup-9-4"></a>**Check**: `uv sync && uv run pytest -q` shows every test failing.
5. <a id="setup-9-5"></a>**Run**: `uv run adws/adw_plan_build_test.py "Build the application described in AGENTS.md so that all acceptance tests pass with uv run pytest -q."`
   It plans, builds, tests, fixes up to 3 times and commits ([readme-10](README-translated.md#readme-10)).
6. <a id="setup-9-6"></a>**Verify** ([lesson-16](lessons-learned.md#lesson-16), [tip-25](tips-and-shortcuts.md#tip-25)): rerun `uv run pytest -q`;
   confirm no protected file changed; check cost and time with `just sessions` ([tip-10](tips-and-shortcuts.md#tip-10));
   try the application on real input.

Effort: steps 2 to 6 take about 20 minutes plus the run. Step 1 is where the human's time belongs.
