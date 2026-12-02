---
title: "Timing Matters"
summary: "Modeling when the next smart-home action occurs, using temporal embeddings and a hybrid Transformer–TCN model."
category: "Time series"
domain: "time-series"
status: "Preprint"
affiliation: "IIT Bombay"
dates: "2023–2024"
role: "Co-author · Prof. Pushpak Bhattacharyya"
index_title: "Research"
index_url: "/research/"
featured: false
priority: 7
diagram: "timing"
diagram_alt: "Action and timestamp inputs feed a Transformer and temporal convolution model that predicts time bins."
caption: "Simplified architecture based on the public Timing Matters preprint. For the full model and experimental setup, see the paper."
evidence: "Temporal classification for smart-home event sequences."
links: [{"label":"Preprint","url":"https://arxiv.org/abs/2411.18719"}]
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-contribution","title":"My contribution"},{"id":"evaluation","title":"Evaluation"}]
slug: "timing-matters"
permalink: "/research/timing-matters/"
---

## Problem

Knowing the next action in a smart home is only part of a useful prediction. An assistant also needs to know when that action is likely to occur. Timestamped event sequences contain context about routines, periodicity, and the relationships between actions.

Timing Matters frames next-action timing as a classification problem over intervals within a day.

## Approach

The model combines Transformer-based sequence processing with temporal convolution. Time2Vec and radial-basis-function embeddings provide complementary representations of temporal information. The model uses both the sequence of actions and their timing context.

## My contribution

I co-developed the hybrid temporal prediction model and the timing representations, and contributed to comparisons with reference models. This was collaborative undergraduate research with Shrey Ganatra and Prof. Pushpak Bhattacharyya.

## Evaluation

The [public preprint](https://arxiv.org/abs/2411.18719) documents the smart-home datasets, interval definitions, baselines, and ablations. A timing-classification result depends on the number and width of bins, so comparisons across different discretizations need care.

The work is listed as a preprint rather than a peer-reviewed conference publication. The linked manuscript remains the source for experimental results.
