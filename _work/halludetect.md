---
title: "HalluDetect"
summary: "Detecting and evaluating factual errors in multi-turn legal language-model systems."
category: "LLM reliability"
domain: "llm"
status: "EMNLP 2025"
affiliation: "IIT Bombay · NLSIU collaborators"
dates: "2024–2025"
role: "First author · collaborative research"
index_title: "Research"
index_url: "/research/"
featured: true
priority: 3
diagram: "reliability"
diagram_alt: "Dialogue and reference material enter a detector that identifies unsupported spans."
caption: "Redrawn conceptual detection workflow, based on the published HalluDetect paper. Detection and response-generation metrics describe separate systems."
evidence: "Published detector F1: 68.92%."
links: [{"label":"Paper","url":"https://aclanthology.org/2025.emnlp-industry.128/"},{"label":"Code & data","url":"https://github.com/Spandan2003/halludetect"},{"label":"Earlier report","url":"/assets/pdf/research/chatbot.pdf"}]
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-contribution","title":"My contribution"},{"id":"published-results","title":"Published results"},{"id":"limitations","title":"Limitations"}]
slug: "halludetect"
permalink: "/research/halludetect/"
---

## Problem

A retrieval-augmented legal assistant can still make unsupported statements. Across a conversation, a factual error may depend on an earlier exchange or a mismatch between the answer and its reference material. Evaluating isolated answers misses part of that context.

HalluDetect studies this problem in consumer-law conversations. The work appeared in the **EMNLP 2025 Industry Track**, with collaborators at IIT Bombay and the National Law School of India University.

## Approach

The research separates two questions: how to identify hallucinated content, and how to generate responses that contain fewer errors. The detector examines conversational context and identifies problematic spans. The mitigation study compares five chatbot designs, including retrieval, prompting, fact checking, editing, and an agent-based approach.

## My contribution

As first author, I co-developed and evaluated the detection and mitigation framework and contributed to the experimental comparisons across conversational legal-assistant pipelines. The paper and public repository provide the full methods, evaluation details, and team attribution.

## Published results

<div class="result-grid">
<div class="result-box"><span class="result-value">68.92%</span><p>HalluDetect's reported detector F1.</p></div>
<div class="result-box"><span class="result-value">96.13%</span><p>AgentBot's reported token accuracy, a separate response-generation metric.</p></div>
</div>

AgentBot also reports **0.4159 hallucinations per turn** in the paper's evaluation. These measurements apply to the studied legal-domain setup; the token-accuracy result is not the detector's F1.

Source: [published paper, evaluation and results](https://aclanthology.org/2025.emnlp-industry.128/).

## Limitations

These experiments evaluate factual reliability within a specific conversational setting. They do not establish that a system is error-free or that the same measurements transfer to other domains. Detection quality and the reliability of generated answers need separate evaluation.
