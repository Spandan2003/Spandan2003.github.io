---
title: "Semantic RND"
summary: "Semantic novelty estimation and normalized intrinsic rewards for language-model reinforcement learning."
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
evidence: "Semantic encoders · RND · reward normalization"
links: [{"label": "Code", "url": "https://github.com/k-rt-k/CuriousLLMs"}]
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-contribution","title":"My contribution"},{"id":"evaluation-perspective","title":"Evaluation perspective"}]
slug: "semantic-rnd"
permalink: "/projects/semantic-rnd/"
---

## Problem

Correctness rewards tell a reasoning model whether an answer succeeded, but they say less about the range of reasoning paths explored. A curiosity reward offers another signal: how unfamiliar a response appears in a semantic representation space.

Semantic RND is part of the collaborative CuriousLLMs project, which explores semantic novelty and intrinsic rewards for language-model reinforcement learning.

## Approach

A transformer encoder maps problem–response pairs into embeddings. A frozen, randomly initialized target network and a trainable predictor operate on those representations; their prediction error supplies the novelty signal.

The implementation separates embedding normalization from reward normalization. Optional embedding statistics are initialized and frozen, keeping a consistent input representation as the predictor learns. Intrinsic rewards use running statistics and groupwise normalization to control their scale.

The project also includes training code for incorporating curiosity rewards into language-model reinforcement learning. Novelty must be interpreted alongside task correctness: a different response is not necessarily a better one.

## My contribution

I contributed the encoder and Semantic RND implementation, normalization, and RND experiments. My work focused on how pooling, embedding representations, predictor learning, and reward scaling affect the novelty signal.

The original collaborative repository contains the inspectable [encoder](https://github.com/k-rt-k/CuriousLLMs/blob/main/encoder.py) and [RND components](https://github.com/k-rt-k/CuriousLLMs/blob/main/rnd.py), along with experiment notebooks and training integration.

## Evaluation perspective

Component-level novelty behavior and end-to-end reasoning accuracy answer different questions. Useful checks include whether predictor error falls on familiar examples, whether scores remain comparable as training progresses, and whether reward normalization preserves meaningful differences between responses.

A reasoning evaluation also needs held-out problems, consistent baselines, and checks for sensitivity to the chosen representation. The component experiments investigate reward behavior; reasoning accuracy requires a separate end-to-end comparison.
