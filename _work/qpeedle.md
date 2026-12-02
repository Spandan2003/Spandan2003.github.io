---
title: "QPeedle"
summary: "Exploring memory-efficient fine-tuning with packed NF4 weights, low-rank adapters, and CPU/CUDA operators."
category: "ML systems"
domain: "systems"
status: "In development"
affiliation: "Carnegie Mellon University"
dates: "Fall 2026–present"
role: "Deep Learning Systems project"
index_title: "Projects"
index_url: "/projects/"
featured: true
priority: 2
diagram: "nf4"
diagram_alt: "Frozen NF4 base weights combined with two trainable low-rank adapter matrices A and B."
caption: "Schematic of the quantized-base-plus-adapter idea. It illustrates the method, rather than a measured implementation result."
evidence: "Focus: memory, throughput, and training trade-offs."
links: []
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-focus","title":"My focus"},{"id":"evaluation","title":"Evaluation"}]
slug: "qpeedle"
permalink: "/projects/qpeedle/"
---

## Problem

Full fine-tuning stores more than a model's weights. Gradients, optimizer state, and intermediate activations all contribute to the memory footprint. Low-rank adaptation reduces the trainable parameter set; quantizing the frozen base weights addresses a different part of the memory budget.

QPeedle is a deep learning systems project investigating how these choices fit together in a custom automatic-differentiation framework.

## Approach

The project centers on blockwise NF4 quantization and low-rank adapters. Two four-bit values can share an eight-bit storage element. A quantized linear operation must interpret those values and their scales while preserving the gradient paths needed to train the adapters.

That creates a practical design question: when should weights be reconstructed, and how much temporary storage should an operator use? A smaller stored model does not automatically imply a proportionally smaller training peak.

## My focus

I am developing the integration of packed quantized weights, adapter layers, and quantization-aware forward and backward operations. The project spans CPU/CUDA operators and the interaction between low-level storage and the computation graph.

## Evaluation

The intended comparison is full fine-tuning versus LoRA versus quantized-base adaptation, with separate measurements for peak memory, throughput, and language-model quality. A useful comparison must hold the model, workload, batch configuration, precision, and hardware constant.

The project is in development. Benchmark results will be added when the final implementation and measurement setup are available.
