# Tips and shortcuts

Practical moves that saved time in this project.
Related: [troubleshooting.md](troubleshooting.md) · [setup-guide.md](setup-guide.md)

## Models and Pi

- <a id="tip-1"></a>**tip-1 · Cheapest end-to-end test of a model**:
  `pi -p --no-session --no-tools --no-context-files --provider openrouter --model google/gemini-3.6-flash "Reply with exactly one word: ready"`
  costs about $0.0004 and can only fail on the key, the network or the model.
- <a id="tip-2"></a>**tip-2 · Is Pi ready?** `pi auth check --provider openrouter` prints `ready`, `not_ready` or `invalid`.
- <a id="tip-3"></a>**tip-3 · Which models can my key use?** `pi --list-models <search>`, for example `pi --list-models gemini`.
- <a id="tip-4"></a>**tip-4 · Save keys safely**: `pi auth login <provider> --api-key` asks for the key, keeps it out of
  shell history, and stores it outside every repo.
- <a id="tip-5"></a>**tip-5 · Analyse an agent run**: SSSF keeps `adws/adw_data/sessions/<run id>/<agent>/raw_output.jsonl`;
  each `message_end` event holds the tokens and cost of one turn.

## OpenRouter

- <a id="tip-6"></a>**tip-6 · Spending control**: prepaid credit, auto top-up off, a credit limit per key,
  two-step verification on the account.
- <a id="tip-7"></a>**tip-7 · Proof of a call**: the Logs page lists model, app, cost and tokens of every call.
- <a id="tip-8"></a>**tip-8 · Create keys on the computer that uses them**, so the key is pasted once and never travels through notes or messages.

## SSSF

- <a id="tip-9"></a>**tip-9 · Try SSSF safely**: install it into a scratch repo outside your project (`~/dev/sssf-demo`), never into the reference clone.
- <a id="tip-10"></a>**tip-10 · See what happened**: `just sessions` lists runs with status, request, tokens and cost.

## Git and GitHub

- <a id="tip-11"></a>**tip-11 · Why is a file ignored?** `git check-ignore -v <path>` names the rule and the line.
- <a id="tip-12"></a>**tip-12 · Overview of history**: `git log --oneline --graph --all`.
- <a id="tip-13"></a>**tip-13 · Mark a milestone**: `git tag -a <name> -m "<message>" && git push origin <name>`; a plain `git push` does not send tags.
- <a id="tip-14"></a>**tip-14 · Find nested repositories**: `find . -name .git -prune`.

## draw.io diagrams for the mapper

- <a id="tip-15"></a>**tip-15 · Diagram rules in one line**: first page only; line 1 = concept name, further lines = definition;
  a box ending with `?` is a question; label every arrow with a verb; save uncompressed.
- <a id="tip-16"></a>**tip-16 · Two jobs, two pages**: schema on page 1, notes and study activities on page 2.
- <a id="tip-17"></a>**tip-17 · Emphasis without changing meaning**: thicker borders and shapes are style only; the mapper ignores them.

## IntelliJ

- <a id="tip-18"></a>**tip-18 · After moving `.git` folders**: Settings → Version Control → Directory Mappings; keep only `<Project>`.

## Working with an AI assistant

- <a id="tip-19"></a>**tip-19 · Labelled answers**: ask for `{word}-{number}` labels and reply with "Ad label" to point at exactly one item.
- <a id="tip-20"></a>**tip-20 · Plan mode as "discuss first"**: nothing changes until you approve the plan.
- <a id="tip-21"></a>**tip-21 · Verify generated files with small scripts**: link checks, diagram rule checks and layout checks caught real problems before review.
- <a id="tip-22"></a>**tip-22 · When a safety hook blocks a command because of a word** (commit, tag, environment file), rephrase the command; don't switch the hook off.
- <a id="tip-23"></a>**tip-23 · Before moving or deleting**, check what is running in a folder: `lsof +D <folder>`.
