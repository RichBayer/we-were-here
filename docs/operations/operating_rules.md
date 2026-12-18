# We Were Here · V2 operating rules

## Creative scope

Keep discussion conversational and easy to hear aloud. Protect the creative
phase. Develop images, connections and questions. Let the owner decide when
to move to technical planning, historical research or making things.
Treat proposed scenes as ideas until sourced. Attribute personal testimony
and make disagreements visible. Never invent a witness or a quotation.

This repository is public. Keep private conversations, credentials, raw
submissions, identifying information and sensitive evidence outside it.
Do not promise confidentiality or invite submissions. A documentation
request conveys no authority for outreach, intake, publication of testimony,
deployment, purchases, installations, worker launches or other repository edits.

## Editing and evidence

- Agree the intended file scope with the owner. One request can cover a set.
  A GitHub connector write includes its commit. Read each existing file
  in full and check its current revision first. Write sequentially and
  verify each result. Do not overwrite known conflicting local work.
- Local commits, pushes, merges, deletions and closeout require explicit
  authority. Use only approved tools and environments. Describe the impact
  and intended machine, folder and shell before giving commands. Keep
  risky or dependent steps separate and preserve failures and exit status.
- Do not change shell-wide options or ask for secrets. Never assume remote
  Git evidence describes a personal computer. Reconcile known conflicts
  before edits. Report remote-only saves and any synchronization still due.
- Save the substance first in its approved home. Keep the creative journey
  in docs/vision/origins.md and editorial direction in docs/vision/stories.md.
  Preserve why a choice changed, alternatives, unresolved issues and limits.
  Later, keep research with sources, design with rationale, and experiments
  with observations, failures and reproducible evidence. Avoid duplicate records.
- Use short readable lines. Never pack a history into a work log. Below
  optional YAML front matter the limits are README 80 lines, menu 20,
  rules 150 and each log 80. Adjust limits only with owner agreement and
  update the checker consistently. No empty planning or closeout files.

## Session protocol

### Resume

Read README.md, docs/ai-operations/resume_prompt.md on main and these rules.
Only that menu opens work. Present the labels and purposes, recommend a
path and follow the owner's selection. An explicit path request selects it.
Read docs/logs/<path>.md on its named branch, all required sources and the
latest 15 commit messages or all if fewer exist. In three or four plain
sentences give the purpose, progress, exact next action and unseen evidence.
Respect the selected phase. Do not start other work from a parked idea.

### Session check

Planning and approved GitHub-only documentation edits need remote revision
checks. For local-dependent work first verify the checkout, branch, working
tree and remote relationship. From the project root in a POSIX shell run
the following with the selected branch and path name (without .md).
This fetches remote refs and runs the committed checker in memory.

```sh
(git fetch -q origin && git show origin/main:scripts/session_check.py | python3 - main creative_direction) || echo "SESSION CHECK: FAIL (could not fetch or run)"
```

Only a final SESSION CHECK: PASS counts. If missing or failed, stop the
local-dependent action and explain what needs attention. Inspect actual
status and ahead/behind counts separately. Structural success cannot prove
clean synchronization, factual accuracy or complete creative recovery.

### Save progress

At meaningful checkpoints or before a pause, preserve approved substantive
changes first. Re-read the current log and rewrite it as a short route to
those sources. Keep these seven headings in order.

1. **Purpose** gives the goal, what it informs and what completion means.
2. **Gates** uses Gate | Status | Evidence and limits. One row per outcome.
   Status is PASS, OPEN or FAIL based on evidence. Owner approves label changes.
3. **Last session** records recent results and supporting commit references.
4. **Decisions in force** links current decisions to dates and reasons.
5. **Next** starts with branch, last verified local status and uncommitted
   work. Give the next permitted action, blockers, approvals and evidence limits.
6. **Read before working** lists up to six Git paths in backticks with reasons.
7. **Closeout updates** states any proposed menu change or None.

Routine save or handoff permission covers only the active log, only for
evidence or decision changes, with gate labels preserved. Retain or route
anything superseded. Commit as save(<path>): <specific result>. Disclose
unsaved changes and use fast-forward-only synchronization where appropriate.
After interruption, recover the last durable checkpoint before continuing.

### Handoff and closeout

For handoff, save the owning records before the log. If a gate, decision
or next action changed, use handoff(<path>): <specific change> for the log
alone and give a fresh thread the closeout request. Otherwise a normal save
suffices. Handoff does not authorize implementation or final acceptance.

For closeout in a fresh thread, do no new creative work. Independently
recover the purpose, status, reasoning, current boundaries and exact next
step through the committed routes. Verify each PASS and recent claim
against its evidence. Check caps, reads, changed files and missing or
duplicated decisions. Call out evidence that cannot be independently verified.
List gaps for the working thread. Obtain owner acceptance before closing.
Only change the live menu with approval when a path opens or closes.
If the conversation loses context, save and provide a fresh resume phrase.
