# Low-friction interaction patterns

status: draft

## Core
Use scene → meaningful choice → consequence → grounded explanation → continuation. Text A/B/C/…/continue is portable, but not a universal activity format. Avoid forced essay answers and quiz fatigue. Exploratory choices are not scored. No interaction is required merely to advance except a genuine assessment/safety gate.

## Mandatory neutral answer controls
- Begin every new choice unanswered: no option is selected, checked, pressed, visually highlighted, or otherwise suggested before learner input. All choices have equivalent styling and detail; the number of alternatives follows the scenario, not a fixed A/B pattern.
- Prefer direct, equally styled answer buttons. When using stateful controls, initialize the selected value to an explicit empty/null state (never A, index 0, or the first option); do not use a default checked/selected answer. Do not allow automatic selection by the rendering control.
- Clear answer state and prior feedback on every new question. Only an explicit learner click or text answer may select an option or trigger answer-specific feedback. Continue without a choice yields a neutral explanation and no recorded selection.
- If a platform cannot guarantee an empty initial state, use plain text A/B/C/… or free text and wait for learner input; do not render a forced-default widget. Do not reveal the answer before input.
- Export these rules into all self-contained course runtime entrypoints (including single-file downloads), AGENTS/onboarding instructions and acceptance tests. Test first render, after navigating to the next question, explicit selection, and unsupported-widget fallback in each target environment.

## Select the activity by objective
| Objective | Suitable activity |
|---|---|
| Understand a new concept | Observe a concrete example; guided contrast |
| Explain a causal mechanism | Predict a consequence before the explanation |
| Distinguish similar concepts | Compare two or more cases; classify with reasoning |
| Examine competing solutions | Explore trade-offs on common criteria or identify missing information |
| Learn a quantitative relationship | Worked example, then change one variable |
| Retain or transfer | Brief recall, explain in own words, apply to a different case |

Use the simplest suitable interaction, including direct explanation when appropriate. Avoid fixed quotas and repeated A/B questions; do not introduce alternatives merely for variety. Before an exploration supply necessary prerequisites, not the target conclusion. Offer as many meaningful directions as the scenario presents, each with an explanation; allow uncertainty or a free-text alternative when meaningful. Reveal the explanation after a response or 'continue'. Don't treat a preference as an error.

## Spot the misconception
Contrast plausible but mistaken reasoning with a precise correction and counterexample. Follow up naturally in later relevant scenarios.

## Compare perspectives
Use fictional actors with differing constraints. Include risks and realistic alternatives on equivalent criteria; see [evidence and neutrality](evidence-and-neutrality.md). Do not claim one correct preference where facts permit more than one. Do not require disclosure of personal values or opinions.

## Change one variable
For a quantitative exercise begin with a checked worked example; for a qualitative scenario specify the baseline. Change one relevant variable or condition at a time and explicitly keep other assumptions fixed when isolating a consequence. Describe outputs and assumptions. Interactive controls are optional; show equivalent text states.

## Visual interactions
Choose charts, diagrams and variable models only where they support the objective. A chart can make a relationship visible; a slider can let a learner test causality. If unavailable or unsupported, use a text/table comparison. See [visual learning](visual-learning.md).

## Passive learner
If the learner declines input, explain the key insight and continue. No unsupported claim of mastery.

## Platform contract
At development, consult [capability discovery](capability-discovery.md). At learner runtime, use tools actually exposed, not a presumed platform feature. Do not block teaching while researching capabilities.

