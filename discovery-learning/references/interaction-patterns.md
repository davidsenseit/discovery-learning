# Low-friction interaction patterns

status: draft

## Core
Use scene → meaningful choice → consequence → grounded explanation → continuation. A/B/continue is portable. Avoid forced essay answers and quiz fatigue. Exploratory choices are not scored.

## Mandatory neutral answer controls
- Begin every new choice unanswered: no option is selected, checked, pressed, visually highlighted, or otherwise suggested before learner input. All choices have equivalent styling and detail; the number of alternatives follows the scenario, not a fixed A/B pattern.
- Prefer direct, equally styled answer buttons. When using stateful controls, initialize the selected value to an explicit empty/null state (never A, index 0, or the first option); do not use a default checked/selected answer. Do not allow automatic selection by the rendering control.
- Clear answer state and prior feedback on every new question. Only an explicit learner click or text answer may select an option or trigger answer-specific feedback. Continue without a choice yields a neutral explanation and no recorded selection.
- If a platform cannot guarantee an empty initial state, use plain text A/B/C/… or free text and wait for learner input; do not render a forced-default widget. Do not reveal the answer before input.
- Export these rules into all self-contained course runtime entrypoints (including single-file downloads), AGENTS/onboarding instructions and acceptance tests. Test first render, after navigating to the next question, explicit selection, and unsupported-widget fallback in each target environment.

## Exploration and prediction
Offer as many meaningful directions as the scenario presents, or a consequence prediction. Reveal the explanation after a response or 'continue'. Don't treat a preference as an error.

## Spot the misconception
Contrast plausible but mistaken reasoning with a precise correction and counterexample. Follow up naturally in later relevant scenarios.

## Compare perspectives
Use fictional actors with differing constraints. Include risks and realistic alternatives; do not claim one correct preference where facts permit more than one.

## Change one variable
Begin with a checked worked example, change one quantity at a time, describe outputs and mathematical assumptions. Interactive controls are optional; show equivalent text states.

## Visual interactions
Choose charts, diagrams and variable models only where they support the objective. A chart can make a relationship visible; a slider can let a learner test causality. If unavailable or unsupported, use a text/table comparison. See [visual learning](visual-learning.md).

## Passive learner
If the learner declines input, explain the key insight and continue. No unsupported claim of mastery.

## Platform contract
At development, consult [capability discovery](capability-discovery.md). At learner runtime, use tools actually exposed, not a presumed platform feature. Do not block teaching while researching capabilities.

