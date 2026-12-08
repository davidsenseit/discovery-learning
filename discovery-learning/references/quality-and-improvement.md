# Course quality and continuous improvement

status: draft

## Review workflow
- Inspect the actual branch, instruction hierarchy, existing learning objectives, source modules, standalone entrypoints, test evidence, issues and decisions; do not assume a lesson or activity is missing before reading it.
- Trace every objective through prerequisite support, learning activity, explanation, application and evidence of coverage. Check alternatives, continuity, terminology, reveal timing, visual evidence and safety gates; avoid extra content without a learning purpose.
- Verify changed material in all learner entrypoints. Prefer reproducible single-file builds and checks when such files exist; do not conflate a structural check with a real learner run.
- Use [acceptance cases](../tests/acceptance-cases.md) and [platform tests](../tests/platform-capabilities.md) as a reusable baseline; add course-specific checks covering domain facts and known failure modes.

## Independent verification dimensions
Report each dimension as not run, planned, pass, fail, blocked or partial, with date, scope/version, actual findings and evidence. Do not imply that passing one dimension passes any other or that every course requires the same pilot scale.

| Dimension | Required evidence |
|---|---|
| Structure | Objective traceability, dependency order, local links, instructions, source/standalone parity, deterministic builds when applicable |
| Facts and calculations | Relevant subject sources, dates, assumptions, numerical checks, uncertainty and subject expert review when needed |
| Platform behavior | Actual clean-session trials per target client/model: entry, response, next question, continuation, no-widget fallback, pause/resume |
| Participant pilot | Representative audience, tasks, observed comprehension, confusion, completion/friction and qualitative feedback |
| Learning effect | Predefined assessment of understanding and transfer, delayed retention where relevant, documented method and limitations; comparison where claiming improvement |

A release may remain draft or pilot-ready while verification dimensions are incomplete. Do not claim efficacy from successful UI tests, one correct choice, simulated conversations or course completion. Do not claim formal qualification unless required domain standards are actually met.

## Experience feedback loop
For a reported problem, record observed behavior, course/version, context, expected behavior, scope, severity, evidence and whether reproducible. Classify:
- Course-specific: fix subject material or local design.
- General pedagogical/runtime contract: propose a reusable rule or template change.
- Platform-specific: update the relevant capability profile or fallback.
- Recurring failure: add a regression case in the appropriate repository and verify the fix.

Prefer the smallest effective change. Distinguish observed failure from a proposed improvement or untested hypothesis. Record resolution, tests actually run and remaining limitations; retain generalizable examples without personal learner data. Review impact on the entire course, not only the reported section. Propose skill changes in an isolated PR and record skill/version provenance; do not retroactively change existing courses without authorization.

## Minimal test record
Course/version, entrypoint, client/model and relevant plan, date, clean session or existing context, test ID, exact learner input, expected behavior, observed output, pass/fail/blocked/partial, evidence, limitation and follow-up. For participant pilots, collect only necessary information and avoid sensitive personal data. For skill review, label model-based forward tests as simulations, not empirical participant or client testing.
