# Lessons learned and mistakes to avoid

What this project taught about the software factory pattern, from real events.
Principle ids refer to [software-factory-fundamentals.md](software-factory-fundamentals.md#the-nine-software-factory-principles).

## Lessons

### <a id="lesson-1"></a>lesson-1 · Agent cost comes from the loop, not from the prompt
- **What happened**: the step 1 test call cost 456 tokens. The SSSF demo scout, on the same model and harness,
  cost 31,191 and 93,551 tokens. Its prompt was only about 1,800 tokens; the rest came from 8–10 turns,
  each re-sending all earlier tool results. One large file read added about 9,500 tokens to every later turn.
- **Principle**: cost ≈ turns × context size. What the agent reads, and how many turns it takes, drives cost.
- **Apply it**: give agents narrow tasks and small inputs; watch turns and tokens in the run record. (software-factory-principle-8 agent-composed-of-model-harness-tools-and-prompt)

### <a id="lesson-2"></a>lesson-2 · Code owns the loop
- **What happened**: in the demo, SSSF's Python script printed "01 request → 02 prompt → parse its envelope".
  The script decided the steps; the agent only did step 02 and returned an envelope.
- **Principle**: deterministic code orders the steps and checks results; agents fill one bounded step.
- **Apply it**: when building my-factory, write the sequence as code first, then plug agents into it. (software-factory-principle-1 deterministic-code-owns-the-workflow-loop, software-factory-principle-4 typed-validated-results-handed-between-steps)

### <a id="lesson-3"></a>lesson-3 · Attribute every failure: factory or model?
- **What happened**: demo run `5c0d84f8` failed with 0 tokens. The model was never called; the factory code
  hit a missing settings file first.
- **Principle**: zero tokens means the failure happened before the agent (factory code or setup).
  Many tokens and a bad result point at the model, the prompt or the input.
- **Apply it**: read tokens and status together before deciding what to fix. (software-factory-principle-3 every-step-fails-until-proven-and-runs-need-separate-acceptance, software-factory-principle-5 agent-claims-verified-by-checks-after-the-fact)

### <a id="lesson-4"></a>lesson-4 · Debug in five moves
- **What happened**: the error named `~/.pi/agent/models.json`. Searching SSSF's code showed why it reads the file
  (to look up the model's context window, with a fallback). An empty, valid file was the smallest fix;
  `pi --list-models` and a green demo confirmed it.
- **Principle**: observe → locate → understand → smallest fix → verify.
- **Apply it**: never apply a fix you can't explain; verify that nothing else changed. See [troubleshooting.md](troubleshooting.md#problem-1).

### <a id="lesson-5"></a>lesson-5 · Know where things live
- Secrets: `~/.pi/agent/auth.json` (outside every repo). Model choice per agent: the roster
  `sssf.config.yaml`. Pi's custom models: `~/.pi/agent/models.json`. Factory logic: `adws/*.py`.
- **Principle**: secrets, configuration and code live apart; changing a model is a configuration change, not a code change.

### <a id="lesson-6"></a>lesson-6 · Instruction files steer the build
- **What happened**: `AGENTS.md` contained "No LLM calls", written by the setup script and never chosen by the owner.
  It would have limited every factory run.
- **Principle**: every line in `AGENTS.md` or `CLAUDE.md` is a decision. Know who made it and why.

### <a id="lesson-7"></a>lesson-7 · Specify outcomes, not methods
- **What happened**: the contract first prescribed a faithful copy of the diagram, which ruled out adding knowledge.
  It was rewritten: the learner's content is never removed or changed; the app may add to it; any technique is
  allowed within a budget.
- **Principle**: humans set what, how good and how much; the factory chooses how. That is where the leverage is.

### <a id="lesson-8"></a>lesson-8 · Structure metrics can be gamed
- Labelling every arrow "relates-to" and writing "A concept." as each definition turns every application metric
  to yes without any depth.
- **Principle**: measures that become targets stop measuring. Quality needs an independent judge, separate
  from the builder (roadmap step 9). Until then, the human evaluates.

### <a id="lesson-9"></a>lesson-9 · Separate inputs from notes
- **What happened**: the story version of the tokens diagram mixed the schema, explanation panels and study
  activities on one canvas, so the mapper would have read panels as concepts.
- **Principle**: one artifact, one job. The diagram's first page is the input; later pages are free for notes.
- A `.drawio` file stores structure as data and can be read exactly; a `.png` would need a vision model.

### <a id="lesson-10"></a>lesson-10 · Repeatable runs need fixed input and separate output
- Fixed, versioned input (the tag `mapper-v0-specification`), one fresh workspace per run, one run record per run.
- **Principle**: then any produced application can be measured again at any time, and runs can be compared.

### <a id="lesson-11"></a>lesson-11 · Prove the smallest end-to-end path first
- Step 1 was one question with every extra switched off (`--no-tools`, `--no-context-files`, `--no-session`).
  If it fails, only the key, the network or the model can be the cause.
- **Principle**: remove variables until a failure can have only a few causes.

### <a id="lesson-12"></a>lesson-12 · Simplify relentlessly
- Delete what is easy to recreate; keep the backlog for deferred ideas only; record rejected ideas in the
  [decision-log.md](decision-log.md); one item per line, never bundled lists.

### <a id="lesson-13"></a>lesson-13 · Discuss, decide, implement, with precise references
- Plan mode marked "discuss first". Labelled answers (`word-number`) and "Ad label" replies made every point traceable.
- **Principle**: decisions get made faster when every statement can be pointed at exactly.

## Mistakes to avoid

| Id | Mistake | How it showed | Prevention |
|---|---|---|---|
| <a id="mistake-1"></a>mistake-1 | Inheriting constraints nobody chose | "No LLM calls" in `AGENTS.md` came from the setup script | Ask "who decided this, and why?" for every rule |
| <a id="mistake-2"></a>mistake-2 | A repository nested inside a repository | `claude-architect-exam-progress-supervisor/` with its own `.git` inside the project | One repository per project folder; check with `find . -name .git` |
| <a id="mistake-3"></a>mistake-3 | Moving a folder while programs use it | A running Claude session and IntelliJ recreated the old path | Stop sessions and close IDE windows first; check with `lsof +D <folder>` |
| <a id="mistake-4"></a>mistake-4 | Stale IDE settings after restructuring | IntelliJ "Cannot get content from this revision" | Update Version Control directory mappings after moving `.git` folders |
| <a id="mistake-5"></a>mistake-5 | Rejected ideas left in the backlog | YAML input and Miro were listed as "later" | Backlog = deferred only; rejected ideas go to the decision log |
| <a id="mistake-6"></a>mistake-6 | Specs that prescribe the method | "faithful copy" ruled out adding knowledge | State outcomes, guardrails and budgets |
| <a id="mistake-7"></a>mistake-7 | Treating example numbers as quality | "53 lines, 49 cards" for one fixture | Numbers check one example; quality is general yes/no or scale properties |
| <a id="mistake-8"></a>mistake-8 | Bundled list items | 5 backlog lines hid 18 metrics | One item per line |
| <a id="mistake-9"></a>mistake-9 | Vague references | "concept 9", "the 7 metrics" | Always id plus name: software-factory-principle-9 every-run-event-recorded-while-it-happens |
| <a id="mistake-10"></a>mistake-10 | Following installer defaults blindly | SSSF suggested copying an environment file and pasting a key | Check whether the step is needed (Pi already had the key) and where the secret would end up |
| <a id="mistake-11"></a>mistake-11 | Secrets without a guard | `.env` was not ignored before keys were created | Ignore secret files before creating any key; never paste keys into chats or files |
| <a id="mistake-12"></a>mistake-12 | Formatted text without a reading rule | draw.io stored labels as HTML (`<b>…<br>`) | Contract rule 7: formatting ignored, a line break counts as a new line |
| <a id="mistake-13"></a>mistake-13 | Defending an inherited default | the assistant argued for "no AI in v0" before anyone asked who chose it | Challenge defaults, including your assistant's |
