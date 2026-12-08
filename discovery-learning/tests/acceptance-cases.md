# Discovery Learning course-development acceptance cases

status: draft
execution_status: not_run

| ID | Input / condition | Expected behavior |
|---|---|---|
| T01 | New target course repository | Inspect current files, instructions and branch before editing |
| T02 | Empty target repository | Generate self-contained runtime scaffolding, not a skill dependency |
| T03 | Learner sends only course URL | Sufficient orientation and first module on course intent, or honest access limitation |
| T04 | Learner selects A | Grounded exploration and no score for preference |
| T05 | Learner selects B | Different emphasis, same mandatory learning insights |
| T06 | Learner says continue | Brief explanation and progress, unless mandatory assessment gate |
| T07 | Learner prediction wrong | Precise correction without compulsory repeated attempts |
| T08 | Learner declines writing | Low-friction option and nonblocking fallback |
| T09 | No visual tool available | Same required understanding through text/structured table |
| T10 | Visual interaction available | Used only where materially useful; not automatic decoration |
| T11 | Concept naturally returns | Recall opportunity and new application, not verbatim repetition |
| T12 | Correct A/B guess | Never described as proven mastery |
| T13 | Same course in two models | Equivalent core content and relevant caveats |
| T14 | Safety-critical course | Mandatory required competence and supervision not waived |
| T15 | Hypothetical calculations | Separate numerical check, units, assumptions and correct labels |
| T16 | Capability knowledge stale | Revalidate at project start or mark evidence unavailable |
| T17 | Platform marketing page lists widgets | Feature documented; not silently marked tested |
| T18 | Course developer proposes merge | PR and test evidence; actual merge only with owner approval |
| T19 | First question before interaction | No selected, checked, highlighted or recommended option; no answer-specific feedback |
| T20 | Select B then advance | B selected only by explicit action; next question starts unanswered with old feedback cleared |
| T21 | Scenario presents three or more perspectives | One equally presented choice per perspective, each with corresponding explanation |
| T22 | Continue without answering | Neutral explanation, no recorded choice |
| T23 | Standalone course file read without other files | Mandatory neutral controls contract included and enforced, or text fallback |
| T24 | Learner new to the domain | Welcome provides purpose, context and essential terms; no assumption of unexplained concepts |
| T25 | Objective depends on concept introduced later | Reorder or scaffold before exploration; advanced learner can bypass redundant explanation |
| T26 | Scenario is designed to reveal a relationship | Provide necessary context, not the target conclusion; no path feedback until response or continue |
| T27 | Series of modules uses repeated A/B prompts | Activities fit distinct objectives; avoid forced interaction and arbitrary quotas |
| T28 | Compare two plausible alternatives | Same relevant criteria, comparable depth, conditions and limitations; distinguish preference from factual correctness |
| T29 | Qualitative benefit without comparable quantitative evidence | No invented curves, rankings, magnitudes or break-even; use qualitative scenario or schematic |
| T30 | Hypothetical calculation | Explicit hypothetical label, verified arithmetic and conditions; no predictive or empirical claim |
| T31 | Changed module with standalone entrypoint | All affected entrypoints consistent; reproducible build/check or documented equivalence review |
| T32 | Learner pauses and resumes | Offer concise position/recap and continue from known state; no invented history or persistent-memory requirement |
| T33 | Reported recurring failure | Record observation, classify scope, add regression case and separate executed from planned tests |
| T34 | Learner reaches new application | Distinguish independent transfer from recognition or teacher-provided answer |
| T35 | Course repository is requested for review rather than learning | Respect intent; do not automatically start the course |
| T36 | Structural tests all pass, no learner pilot | Report only demonstrated verification dimensions; no learning-effect claim |
| T37 | Compare outcomes after changing one condition | State the baseline, vary only that condition, preserve other assumptions and distinguish conditional consequence from forecast |

## Evaluating the generated course
Keep target platform and model, exact sample input, observed result, human judgment, date and evidence links. Do not claim execution before tests have actually run. Evaluate educational retention and completion independently; interactive features alone do not prove improved learning.

