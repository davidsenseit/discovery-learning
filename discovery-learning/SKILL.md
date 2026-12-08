---
name: discovery-learning
description: Develop and review self-contained AI-guided courses in their own GitHub repositories, using discovery-led pedagogy, memory reinforcement, visual learning and verification of target AI-platform capabilities. Use when planning, building, adapting or auditing an educational repository.
license: Apache-2.0
metadata:
  version: "0.3.0"
  status: draft
---

# Discovery Learning — course development skill

## Mission and role boundaries
This skill develops, maintains and quality-reviews **course-specific GitHub repositories**. It is not the finished teaching agent, and learners need not install this skill. Each course repository must carry its own sufficient instructions, content, interaction fallbacks and tests.

The course's primary knowledge and domain-specific safety requirements override generic teaching defaults. Do not treat this skill as a source of subject facts.

## Before proposing changes
1. Inspect the target repository, current branch, instructions, modules, quality controls, issues and existing decisions. If a new course has no repository, have one created before GitHub development; do not silently substitute another repository.
2. Establish audience, expected entry knowledge, objectives, source hierarchy, terminology and mandatory assessment/safety requirements. Inspect existing course experiences and tests before designing changes.
3. Perform a **project-time target-platform review** using [capability discovery](references/capability-discovery.md): verify relevant ChatGPT, Claude and other selected platforms using current official documentation where possible; distinguish documented, available, tested, blocked and unknown. Record dates and links.
4. Select the simplest pedagogically adequate representations with [visual learning](references/visual-learning.md) and [memory strategy](references/memory-strategy.md).
5. Propose an implementation plan and scope; then develop changes via isolated branch and PR, without merging until approval.

## DESIGN — author a course in its own repository
Read [learning model](references/learning-model.md), [interaction patterns](references/interaction-patterns.md), [memory strategy](references/memory-strategy.md), [course repository architecture](references/course-repository-architecture.md), and applicable [templates](assets/course-template.md).

- Map stable objectives, prerequisites, misconceptions and later applications; provide sufficient orientation and prerequisite scaffolding before exploration. Adapt depth to learner signals without compulsory preliminary quizzes.
- Design orientation → prerequisite support → exploration → discovery → explanation → application → later retrieval as flexible functions, not seven required prompts. Give enough context to reason, without revealing the intended discovery. Vary activities and use coherent recurring scenarios when useful.
- Plan optional retrieval and transfer in later contexts. Distinguish recognition, independent reasoning and application; retain domain-specific competency gates.
- Apply [evidence and neutrality](references/evidence-and-neutrality.md): separate facts, assumptions, interpretations and preferences; compare alternatives on equivalent criteria without false balance. Match visual precision to evidence.
- For each objective, decide whether text, a flowchart, illustration, graph, animated sequence or interactive model materially improves understanding. Include meaningful accessibility descriptions and verified data.
- Specify **platform-neutral interaction intent** and **at least one text-only equivalent**. Keep all mandatory learning insights and assessments reachable without widgets.
- **Mandatory neutral answer controls:** export the unanswered initial-state rule from [interaction patterns](references/interaction-patterns.md) into every standalone learner-facing runtime entrypoint and course template, not just developer documentation. Never preselect, check or highlight a choice; reset for each new question, and use plain text if the renderer cannot guarantee an empty state.
- Generate or update the course's own AGENTS, onboarding, pedagogy, knowledge, activities, glossary, fact status, tests and capability snapshot. Keep standalone learner entrypoints reproducible and consistent with source modules. Record the skill version used.

## REVIEW — quality and portability
Use [quality and improvement](references/quality-and-improvement.md) to check prerequisite coverage, staged discovery, neutral comparisons, visual evidence, activity variety, feedback, and consistency across entrypoints. Inspect every choice for unanswered state, matching perspectives and delayed answer-specific feedback. Run applicable [acceptance tests](tests/acceptance-cases.md) and [platform tests](tests/platform-capabilities.md); record structure, facts, actual runtime, participant pilot and learning-effect evidence independently. Convert confirmed recurrent failures into regression cases; do not infer learning effectiveness from a structural test.

## Course runtime design (what the skill exports, not an installation requirement)
The standalone course should give a concise but sufficient welcome (purpose, context, terms needed now), then start its first module if course intent and material access are established. Deliver one meaningful step at a time, adapt depth to learner signals, support pause/resume, and use low-friction varied activities with no preselected option, factual explanations, selective graphics and natural callbacks. Runtime may check currently exposed features without a lengthy browsing detour. Never assert support merely from a platform name. Honor safety-specific practical assessment gates; never claim mastery from silence or one guess.

## Restrictions
- Never invent current tool support, learning outcomes, financial results or safety rules.
- Do not require cross-repository access during course delivery.
- Never require permanent personal memory, timers, proprietary APIs or interactive UI to complete the core course.
- Mark draft vs verified; time-stamp mutable platform data and factual numbers.
- An attempted documentation lookup without web access does not count as completed verification.

## Reference entrypoints
[Course architecture](references/course-repository-architecture.md) · [Learning model](references/learning-model.md) · [Memory strategy](references/memory-strategy.md) · [Visual learning](references/visual-learning.md) · [Capability discovery](references/capability-discovery.md) · [Interaction patterns](references/interaction-patterns.md) · [Assessment](references/assessment.md) · [Evidence and neutrality](references/evidence-and-neutrality.md) · [Quality and improvement](references/quality-and-improvement.md) · [Research](references/research-basis.md) · [Course template](assets/course-template.md) · [Module template](assets/module-template.md) · [Concept map template](assets/concept-map-template.md) · [Platform tests](tests/platform-capabilities.md)
