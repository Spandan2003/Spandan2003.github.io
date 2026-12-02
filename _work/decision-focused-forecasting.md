---
title: "Decision-focused forecasting"
summary: "Connecting time-series foundation models to downstream battery-storage decisions through differentiable optimization."
category: "Time series"
domain: "time-series"
status: "Research project"
affiliation: "Carnegie Mellon University"
dates: "January–April 2026"
role: "Collaborative research project"
index_title: "Projects"
index_url: "/projects/"
featured: true
priority: 5
diagram: "decision"
diagram_alt: "A forecast feeds a dispatch optimizer and a decision; a decision-aware training signal returns to the forecasting model."
caption: "Conceptual forecast–optimization–decision pipeline. It illustrates the learning objective, not a measured trading or operational result."
evidence: "MOMENT · LoRA · CVXPYLayers"
links: [{"label": "Code", "url": "https://github.com/saloper/decision-focused-fine-tuning"}]
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-contribution","title":"My contribution"},{"id":"evaluation-perspective","title":"Evaluation perspective"}]
slug: "decision-focused-forecasting"
permalink: "/projects/decision-focused-forecasting/"
---

## Problem

The forecast with the smallest prediction error is not necessarily the forecast that leads to the best decision. In battery-storage energy arbitrage, the value of a prediction depends on when a downstream optimizer chooses to charge or discharge.

This collaborative project examines the interface between pretrained temporal representations and decision-focused learning.

## Approach

The framework couples a MOMENT time-series model with a differentiable battery-arbitrage optimization layer through CVXPYLayers. Low-rank adaptation offers a way to adapt the pretrained model while keeping most of its parameters frozen.

The public implementation includes a [MOMENT LoRA wrapper](https://github.com/saloper/decision-focused-fine-tuning/blob/main/src/dfft/models/momentLora.py) and a [battery optimization layer](https://github.com/saloper/decision-focused-fine-tuning/blob/main/src/dfft/models/aribtrage.py). It also provides forecasting baselines including LSTM, GRU, MLP, and TCN models.

An ordinary forecasting objective asks the model to predict observations accurately. A decision-aware objective considers the consequence of those predictions after the optimizer acts on them.

## My contribution

I contributed to fine-tuning, LoRA and baseline experiments, and analysis of forecasting-based versus decision-aware objectives. The work involved examining how model adaptation and the training objective affect downstream decision quality.

The original repository includes the shared implementation, experiment configurations, and analysis tools.

## Evaluation perspective

A decision-focused system needs both forecasting and decision-quality evaluation. Regret is meaningful only with an explicit oracle, objective, constraint set, and test protocol. Comparisons should also distinguish the benefit of a pretrained representation from the effect of changing the training objective.

The project explored generalization limits as well as model performance, including the distinction between forecasting loss and downstream decision quality.
