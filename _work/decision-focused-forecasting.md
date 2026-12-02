---
title: "Decision-focused forecasting"
summary: "Connecting time-series foundation models to downstream battery-storage decisions through differentiable optimization."
category: "Time series"
domain: "time-series"
status: "Research project"
affiliation: "Carnegie Mellon University"
dates: "January–April 2026"
role: "Research project"
index_title: "Projects"
index_url: "/projects/"
featured: true
priority: 5
diagram: "decision"
diagram_alt: "A forecast feeds a dispatch optimizer and a decision; a decision-aware training signal returns to the forecasting model."
caption: "Conceptual forecast–optimization–decision pipeline. It illustrates the learning objective, not a measured trading or operational result."
evidence: "MOMENT · LoRA · CVXPYLayers"
links: []
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-contribution","title":"My contribution"},{"id":"evaluation-perspective","title":"Evaluation perspective"}]
slug: "decision-focused-forecasting"
permalink: "/projects/decision-focused-forecasting/"
---

## Problem

The forecast with the smallest prediction error is not necessarily the forecast that leads to the best decision. In battery-storage energy arbitrage, the value of a prediction depends on when a downstream optimizer chooses to charge or discharge.

This project examines the interface between pretrained temporal representations and decision-focused learning.

## Approach

The framework couples a MOMENT time-series model with a differentiable convex optimization layer through CVXPYLayers. Low-rank adaptation provides a way to adapt the pretrained model. The downstream task is battery-storage dispatch for energy arbitrage.

An ordinary forecasting objective asks the model to predict observations accurately. A decision-aware objective also considers the consequence of those predictions after the optimizer acts on them.

## My contribution

I developed the model-to-optimization integration and compared forecasting-based and decision-aware training objectives across neural model families. The work required connecting model outputs to an optimization problem while keeping the overall training path differentiable.

## Evaluation perspective

A decision-focused system needs both forecasting and decision-quality evaluation. Regret is meaningful only with an explicit oracle, objective, constraint set, and test protocol. Comparisons also need to distinguish the benefit of a pretrained representation from the effect of changing the training objective.

The project explored generalization limits as well as model performance, including the distinction between forecasting loss and downstream decision quality.
