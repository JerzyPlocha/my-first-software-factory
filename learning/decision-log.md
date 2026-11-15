# Decision log and journal

Each decision with the options that were rejected and why. Rejected ideas live here, not in a backlog.
Learning files: [curriculum](curriculum.md) · [fundamentals](software-factory-fundamentals.md) · [lessons and mistakes](lessons-learned.md) · [decisions and journal](decision-log.md) · [setup and recipe](setup-guide.md) · [tips](tips-and-shortcuts.md) · [troubleshooting](troubleshooting.md) · [self-check](self-check-questions.md) · [SSSF README po polsku](README-translated.md) · roadmap: [my-factory/docs/ROADMAP.md](../my-factory/docs/ROADMAP.md)

## Decisions

| Id | Date | Decision | Rejected options and why |
|---|---|---|---|
| <a id="decision-1"></a>decision-1 | 2026-11-09 | One git repository for the whole project (learning, my-factory, mapper); the old `.git` folders kept as backups outside | Three repositories: harder to review and merge together |
| <a id="decision-2"></a>decision-2 | 2026-11-09 | Only Jurek commits, pushes, merges, tags; hooks and deny rules enforce it | Letting assistants commit: changes would land without his review |
| <a id="decision-3"></a>decision-3 | 2026-11-09 | Remote model first, local model later (roadmap step 8) | Local first: slower start, weaker models for coding |
| <a id="decision-4"></a>decision-4 | 2026-11-10 | Pi as the agent harness | Claude Code in non-interactive mode: SSSF's adapter for it is only a placeholder, and it is built around one provider |
| <a id="decision-5"></a>decision-5 | 2026-11-12 | OpenRouter as provider, one key with prepaid credit and its own limit | Anthropic, Google or OpenAI directly: one provider only, or weaker spending limits; SSSF's default roster expects OpenRouter |
| <a id="decision-6"></a>decision-6 | 2026-11-11 | Mapper input is a draw.io diagram | YAML written by hand (unreadable); Markdown notes (needs a separate UI); Miro (exports leave out connectors, API needs a token); PNG (needs a vision model) |
| <a id="decision-7"></a>decision-7 | 2026-11-11 | Relationship types are free text; tags removed; questions are a node type | A fixed list of types (strict, unclear errors); tags (extra complexity for v0) |
| <a id="decision-8"></a>decision-8 | 2026-11-11 | Two metric families: application metrics (answered by the app) and factory metrics (answered by the factory); all yes/no; no technical details such as SQLite | One mixed list; numeric scores before the first runs |
| <a id="decision-9"></a>decision-9 | 2026-11-11 | Tag `mapper-v0-specification` marks the agreed v0 spec | Untagged history: no fixed input for repeatable runs |
| <a id="decision-10"></a>decision-10 | 2026-11-13 | Only the first page of a diagram is read; text formatting is ignored | Reading every page (notes would pollute the schema) |
| <a id="decision-11"></a>decision-11 | 2026-11-13 | Flashcards out of v0; `concepts-defined` replaces `cards-available` | Keeping flashcards: partly an anti-pattern for deep schemas |
| <a id="decision-12"></a>decision-12 | 2026-11-13 | "Diagram" instead of "drawing" | "Drawing" suggests free pixels |
| <a id="decision-13"></a>decision-13 | 2026-11-13 | AI ban lifted: the factory chooses any technique within budgets per import (proposed $0.10 and 2 minutes); the learner's content is never removed or changed; the app may add | Human deciding "AI or not": keeps the human in the loop on method |
| <a id="decision-14"></a>decision-14 | 2026-11-13 | The human evaluates the app's output for now; an independent evaluator comes later (roadmap step 9) | Trusting structure metrics alone: they can be gamed |
| <a id="decision-15"></a>decision-15 | 2026-11-15 | Factory runs build outside this repository, in a workspace filled from a git tag of the spec: `~/dev/vanilla-software-factory` for the first run. One workspace per spec version; a new run means refilling the folder or creating a new one. Each run leaves its own run record ([setup-9](setup-guide.md#setup-9), [lesson-10](lessons-learned.md#lesson-10)) | Building in the shared `information-to-knowledge-schema-mapper/src/`: runs overwrite each other |
| <a id="decision-16"></a>decision-16 | 2026-11-15 | The v0 mapper is a mirror: it maps whatever the rules can map, silently ignores the rest (for example a loose arrow), and adds nothing of its own. Validation, gap reports and additions come in later iterations. Narrows decision-13's "may add" for v0; the technique stays free | Ghostwriter (fills gaps with a model: takes the learner's own generation work, may invent wrong content); tutor (adds questions at gaps: kept in the backlog as template questions); rejecting incomplete diagrams (strict input) |
| <a id="decision-17"></a>decision-17 | 2026-11-15 | Names never mix the two domains: `software-factory-principle-N` for how the factory is built, `learning-schema-...` for the learner's knowledge (concept, proposition, linking phrase, question) | One word "concept" for both: it confused the two |
| <a id="decision-18"></a>decision-18 | 2026-11-15 | Jurek decides needs, metrics, thresholds and budgets; technical formats are decided by the assistant or the factory | Jurek deciding output layouts: keeps the human in technical details |
| <a id="decision-19"></a>decision-19 | 2026-11-15 | Run SSSF as shipped ("vanilla") first; build my own factory later ([curriculum task-2](curriculum.md#tasks-for-later)); the roadmap is simplified to Now, Done and Later ([lesson-14](lessons-learned.md#lesson-14)) | Writing a custom factory first: several sessions before any result |
| <a id="decision-20"></a>decision-20 | 2026-11-15 | In the SSSF workspace: real test command, one model for all agents, the spec's tests and spec files in `protected_files`, and the planner narrowed to `specs/plans/` with matching prompts ([setup-9](setup-guide.md#setup-9-3), [lesson-15](lessons-learned.md#lesson-15)) | SSSF's defaults: placeholder tests that always pass, three providers, and a planner able to edit the scenarios |

## Journal

- **2026-11-08**: folders created; setup script `write.sh` filled the first files (including the "No LLM calls" line).
- **2026-11-09**: one repository; root `.gitignore`; roadmap rewritten; `software-factory-principle-reviewer` agent added; `just` installed.
- **2026-11-10**: `gh` installed; first pull request opened; Pi explained and installed (1.5.2).
- **2026-11-11**: mapper spec redesigned around draw.io; metrics in two families; links between specs; tag `mapper-v0-specification`.
- **2026-11-12**: OpenRouter account and key; roadmap step 1 done (one call through Pi, $0.000414); nested exam project moved out.
- **2026-11-13**: tokens-and-embeddings diagrams (original, v-3, story, combined); contract rules 6–8; flashcards out; AI ban lifted.
- **2026-11-14**: roadmap step 2 done (SSSF demo, after the `models.json` fix); learning files written.
- **2026-11-15**, in order:
  - v0 mapper becomes a mirror ([decision-16](#decision-16)); principles and learning terms renamed apart
    ([decision-17](#decision-17)); learning-schema vocabulary added to the mapper's `AGENTS.md`.
  - Roadmap step 3 done: 4 scenarios fail because the mapper doesn't exist yet; tag `fixed-spec-version-for-the-first-run`.
  - Vanilla SSSF chosen and set up in `~/dev/vanilla-software-factory` ([decision-19](#decision-19), [decision-20](#decision-20)).
  - First factory run (`adw_id 62f37260`): plan, build, tests green on the first try, $0.74, about 5 minutes;
    14 tests pass; the built mapper found an arrow without words (Vocabulary → Token ID) in the learner's own
    diagram ([lesson-16](lessons-learned.md#lesson-16)). Roadmap steps 4–6 done.
  - Retrospective: the repeatable recipe written as [setup-9](setup-guide.md#setup-9); lessons 14–17 added.
