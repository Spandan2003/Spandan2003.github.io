---
title: "Semantic RND"
summary: "Semantic curiosity as an intrinsic reward for language-model mathematical reasoning."
category: "LLM learning"
domain: "llm"
status: "Research project"
affiliation: "Carnegie Mellon University"
dates: "September–November 2025"
role: "Research project"
index_title: "Projects"
index_url: "/projects/"
featured: true
priority: 6
diagram: "curiosity"
diagram_alt: "Reasoning trajectories are mapped to semantic novelty rewards that feed policy optimization."
caption: "Schematic of a curiosity-driven learning loop. It does not depict measured reasoning gains or a specific training trace."
evidence: "Random Network Distillation · GRPO · LoRA"
links: []
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-contribution","title":"My contribution"},{"id":"evaluation-perspective","title":"Evaluation perspective"}]
slug: "semantic-rnd"
permalink: "/projects/semantic-rnd/"
---

## Problem

Correctness rewards tell a reasoning model whether an answer succeeded, but they say less about the diversity of the reasoning paths it explored. A curiosity reward offers another training signal: how unfamiliar a trajectory appears in a chosen representation space.

Semantic RND studies this idea for mathematical reasoning with language models.

## Approach

Random Network Distillation estimates novelty through a prediction task involving a fixed target network and a learned predictor. Here, the novelty signal is tied to semantic representations of reasoning trajectories and integrated with Group Relative Policy Optimization.

The central design question is what should count as novel. Surface variation in text may not correspond to a different mathematical strategy, while a useful new strategy may share language with familiar reasoning.

## My contribution

I brought together semantic representations, RND-style intrinsic rewards, and LoRA-based language-model post-training. The experimentation examined choices in embedding representations, novelty estimation, reward normalization, and training stability.

## Evaluation perspective

An intrinsic reward should be evaluated against correctness and generalization, not rewarded diversity alone. Useful comparisons include a consistent GRPO baseline, held-out reasoning problems, and checks for sensitivity to representation choices.

The project examined mathematical reasoning tasks, including AIME-style evaluation. The emphasis is on assessing the reward's effect on both reasoning diversity and correctness.
