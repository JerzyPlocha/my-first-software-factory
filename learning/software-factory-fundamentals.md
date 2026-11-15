# Software factory fundamentals

How a software factory works, explained with the pieces this project uses.
Learning files: [curriculum](curriculum.md) · [fundamentals](software-factory-fundamentals.md) · [lessons and mistakes](lessons-learned.md) · [decisions and journal](decision-log.md) · [setup and recipe](setup-guide.md) · [tips](tips-and-shortcuts.md) · [troubleshooting](troubleshooting.md) · [self-check](self-check-questions.md) · [SSSF README po polsku](README-translated.md)

## The big picture

```
needs + contract + metrics (the spec, written by a human)
        │
        ▼
factory code ── runs the loop: plan → build → test → retry ──► run record ──► factory metrics
        │                                                       (who did what, cost, result)
        ▼
agents = model + harness + tools + prompt  (each does one bounded step)
        │
        ▼
the application (here: the mapper) ──► acceptance tests + application metrics
```

- The human decides **what** (needs), **how good** (metrics and thresholds) and **how much** (budgets).
- The factory code decides the **order of steps** and checks every result.
- Agents do the creative work inside one step and hand back a typed result.

## The nine software factory principles

Always refer to them by id and name, never by number alone.

| Id | Name | Meaning | Where we saw it |
|---|---|---|---|
| <a id="software-factory-principle-1"></a>software-factory-principle-1 | deterministic-code-owns-the-workflow-loop | Code decides the order of steps; an agent does one bounded step | SSSF's `adw_prompt.py` printed "01 request → 02 prompt"; the agent did only step 02; [lesson-2](lessons-learned.md#lesson-2), [readme-1](README-translated.md#readme-1) |
| <a id="software-factory-principle-2"></a>software-factory-principle-2 | known-commands-run-as-code-not-as-agent-work | Commands with a known answer (run tests, lint) are run by code, not asked of an agent | SSSF's `adw_quality.py` runs lint, typecheck and build as code; [readme-4](README-translated.md#readme-4); in the workspace `quality.py` runs `uv run pytest -q` |
| <a id="software-factory-principle-3"></a>software-factory-principle-3 | every-step-fails-until-proven-and-runs-need-separate-acceptance | Every step counts as failed until proven otherwise; the run needs a separate acceptance verdict | the envelope must say `success`; acceptance tests decide the run; [lesson-17](lessons-learned.md#lesson-17), [readme-7](README-translated.md#readme-7) |
| <a id="software-factory-principle-4"></a>software-factory-principle-4 | typed-validated-results-handed-between-steps | Steps hand over typed, validated results (envelopes), never a loose conversation | `envelope.json` with status, summary, artifacts, notes for the next agent; [readme-8](README-translated.md#readme-8) |
| <a id="software-factory-principle-5"></a>software-factory-principle-5 | agent-claims-verified-by-checks-after-the-fact | Checks verify what the agent claims, after the fact | SSSF's reviewer judges the code on disk, never the builder's summary; [lesson-16](lessons-learned.md#lesson-16) |
| <a id="software-factory-principle-6"></a>software-factory-principle-6 | failures-corrected-inside-the-same-agent-session | On failure, send a correction into the same agent session instead of starting over | Pi's `--session-id` continues an existing session; [readme-8](README-translated.md#readme-8); not yet seen in a run (the tests passed first time) |
| <a id="software-factory-principle-7"></a>software-factory-principle-7 | agent-write-boundaries-enforced-by-code-with-rollback | Where agents may write is enforced in code, with rollback | SSSF roster `writes: []` for the scout; the mapper's "Where you may write"; [lesson-15](lessons-learned.md#lesson-15): the planner narrowed to `specs/plans/` |
| <a id="software-factory-principle-8"></a>software-factory-principle-8 | agent-composed-of-model-harness-tools-and-prompt | An agent is model + harness + tools + prompt; the model is chosen per role | step 1 test call versus the SSSF demo scout; [lesson-1](lessons-learned.md#lesson-1), [readme-6](README-translated.md#readme-6) |
| <a id="software-factory-principle-9"></a>software-factory-principle-9 | every-run-event-recorded-while-it-happens | Every event is written to the run record while the run happens | `just sessions`, and `events.jsonl` per run; [readme-9](README-translated.md#readme-9), [tip-26](tips-and-shortcuts.md#tip-26) |

## Agents, models and cost

- **Model**: the language model that writes text (here Gemini 3.6 Flash, reached through OpenRouter).
- **Harness**: the program that runs the model in a loop and executes its tool calls (here Pi).
- **Tools**: actions the model may ask for: read a file, list a folder, run a command, write a file.
- **Prompt**: the instructions. The system prompt describes the role; the user prompt carries the request.
- **Turn**: one model answer. An agent that uses tools takes many turns: ask for a tool, get the result, think, ask again.
- **Tokens billed** grow with every turn, because each turn sends the whole conversation so far again.
  **Context filled** is how much of the model's window is occupied at the end. Cost follows tokens billed;
  quality suffers when context gets full.
- Measured in this project:

| Run | Prompt | Tools | Turns | Tokens billed | Cost |
|---|---|---|---|---|---|
| step 1 test call | Pi's default system prompt + one sentence | none | 1 | 456 | $0.0004 |
| SSSF demo, "one-line summary" | SSSF scout prompt (about 1,800 tokens with tool descriptions) | ls, find, 4× read, write | 8 | 93,551 | $0.0355 |
| SSSF demo, "list top-level directories" | same scout prompt | 5× ls, 2× bash, read, write | 10 | 31,191 | $0.0284 |
| first factory run, planner (`adw_id 62f37260`) | SSSF planner prompt + the mapper spec | reads files, writes the plan | many | 529,214 | $0.2171 |
| first factory run, builder | SSSF builder prompt + the plan | reads, writes, runs commands | many | 1,849,718 | $0.5216 |

  The prompt itself was small. Most tokens came from **tool results being re-sent on every turn**:
  one large file read in turn 3 of the summary run added about 9,500 tokens to every later turn.
- **Thinking tokens** (the model reasoning before it answers) are billed as output.

## Pi

- A small, open-source coding agent harness (MIT licence), driven from the terminal or by a program.
- `pi -p` runs once and prints the answer; `--mode json` streams every event for a program to read;
  `--session-id` continues a session; `--no-tools` and `--no-context-files` strip a call to the minimum.
- Credentials: `pi auth login <provider> --api-key` stores keys in `~/.pi/agent/auth.json`, outside every repo.
- Custom models and providers: `~/.pi/agent/models.json` (empty is valid). SSSF expects this file to exist.
- Pi loads `AGENTS.md` and `CLAUDE.md` from the working folder as context, unless `--no-context-files` is given.
- Pi identifies itself to OpenRouter as app `pi`, so its calls are visible in OpenRouter's logs.

## OpenRouter

- One API key reaches models from many providers (Google, Anthropic, OpenAI and others).
- Prepaid credit is a hard spending limit; leave auto top-up off. A single key can get its own credit limit.
- The Logs page shows every call: model, app, cost, input and output tokens, speed.

## Instruction files: AGENTS.md and CLAUDE.md

- `AGENTS.md` is the brief for any coding agent working in a folder (a cross-tool convention; Pi reads it).
- `CLAUDE.md` is the same idea for Claude Code.
- Every line steers what gets built. Example: one inherited line, "No LLM calls", would have silently
  limited the whole mapper. Treat each line as a decision someone made, and know who made it.

## Claude Code pieces this project uses

- **Skill**: a folder `.claude/skills/<name>/` with a `SKILL.md` and supporting files that Claude Code can load.
  SSSF is distributed as a skill; its `install.py` writes the factory into a repo.
- **Hook**: a script that runs before a tool call and can block it. Ours blocks git commits and history changes;
  a second, user-level hook blocks any command that mentions environment files.
- **Settings and permissions**: `.claude/settings.json` deny rules, per folder.
- **Plan mode**: Claude may only read and plan; used here to mark "discuss first, decide, then implement".
- **Memory**: notes Claude keeps between sessions, such as the response-labelling conventions.

## SSSF (Super Simple Software Factory)

- The factory this project uses as shipped ("vanilla", [lesson-14](lessons-learned.md#lesson-14)) and learns from,
  by IndyDevDan, MIT licence, pinned at commit `de31374`. Its README in Polish: [README-translated.md](README-translated.md);
  using it for a new application: [setup-9](setup-guide.md#setup-9).
- **ADW (AI developer workflow)**: one Python script that chains phases, for example `adw_plan_build_test.py`.
- **Roster**: `adws/adw_sssf_config/sssf.config.yaml`, listing each agent with its model, prompts, tools and allowed writes.
- **Envelope**: SSSF's typed result that every agent must return: `status` (success or fail), `summary`,
  `artifacts`, `notes_for_next_agent`, plus fields per role (a scout adds `findings`, a builder `changed_files`).
  The word comes from messaging systems (content wrapped with metadata); SSSF uses it for agent results.
- **Gate**: code that checks an envelope's claims and sends violations back into the same session.
- **Reviewer**: an agent that checks code against the requested requirements, one by one. It does not judge
  whether the produced application's output is good for its users.
- **Run record**: a SQLite database plus a folder per run (`adws/adw_data/sessions/<run id>/`).

## The mapper's spec

- **Diagram**: the structured input file made in draw.io (boxes, arrows, labels stored as data).
  A `.drawio` file can be read exactly without AI; a `.png` is only pixels and would need a vision model.
- **Schema**: the learning-science term: a network of concepts and open questions in a learner's mind.
  In the app it is the concept graph, with node types concept and question.
- **Learning schema vocabulary** (Joseph Novak's concept mapping, fitting Justin Sung's schema):

| Id | Meaning | In the diagram |
|---|---|---|
| learning-schema-concept | one idea with a name and an optional definition | a box |
| learning-schema-linking-phrase | the words that say how two concepts relate, such as "performs" | the label on an arrow |
| learning-schema-proposition | concept, linking phrase, concept, read as one sentence that can be true or false: "Tokenizer performs Tokenization" | an arrow with its two ends |
| learning-schema-question | something not understood yet, attached where it belongs | a box ending with "?" |
| learning-schema-chunk | a group of concepts and propositions the mind handles as one unit | (not in v0) |
| learning-schema-cross-link | a proposition joining two different chunks; a sign of integrated understanding | (not in v0) |

  Size order: concept < proposition < chunk < schema.
- `needs.md` (business needs), `command-line-contract.md` (commands and transformation rules),
  `application-metrics.md` (yes/no questions about the schema), `backlog.md` (deferred ideas).

## Two families of metrics

| Family | File | Answered by | Ids |
|---|---|---|---|
| application metrics | `information-to-knowledge-schema-mapper/specs/application-metrics.md` | the mapper, about the stored schema | concepts-connected, concepts-defined, relationships-named, questions-present, schema-stored |
| factory metrics | `my-factory/docs/factory-metrics.md` | the factory, from the run record | acceptance-tests-pass, human-edits-absent, recent-runs-reliable, time-within-budget, cost-within-budget, writes-within-boundaries, steps-recorded |

- Acceptance tests judge the application; application metrics judge the schema; factory metrics judge the run.
- Structure metrics can be gamed (label every arrow "relates-to"), so quality needs an independent judge.

## Testing words

- **Fixture**: a prepared input with known expected results, for example a diagram in `tests/fixtures/`.
- **Scenario**: one acceptance test written in plain language (`.feature` file), with test steps behind it.
- **Property-based test**: test code generates many random valid inputs and checks rules that must always hold.
- **Gaming (Goodhart's law)**: when a measure becomes the target, it stops measuring what you meant.

## Glossary

| Term | Meaning |
|---|---|
| acceptance verdict | the final pass or fail of a run, decided separately from the agents' own claims |
| annotated tag | a permanent, named git marker with author, date and message, for milestones |
| budget | the time and cost a run or an import may use |
| context window | the maximum number of tokens a model can hold at once |
| datastore | wherever the app keeps its data; the technique is free |
| diagram | the structured draw.io file the learner makes |
| fixture | a prepared test input with known results |
| guardrail | a rule the factory may not break, such as "no secrets in the repo" |
| harness | the program that runs a model with tools in a loop (Pi) |
| hook | a script Claude Code runs before a tool call; it can block the call |
| marketplace | a git repository listing plugins; added with `/plugin marketplace add owner/repo` |
| model | the language model that produces text |
| plugin | a shareable bundle for Claude Code (manifest `.claude-plugin/plugin.json`) that can hold skills, commands, hooks, subagents and MCP servers; installed per user from a marketplace |
| pull request (PR) | a proposed set of commits for review before merging into `main` |
| roster | the list of agents with their models, prompts and tools |
| run record | everything recorded about one factory run |
| schema | concepts and open questions as a connected whole (learning-science sense) |
| skill | a packaged folder of instructions and files Claude Code can load |
| turn | one answer of the model inside an agent run |
| workspace | the folder outside the project repository where a factory run builds the application, filled from a git tag: `~/dev/vanilla-software-factory` ([decision-15](decision-log.md#decision-15)) |
