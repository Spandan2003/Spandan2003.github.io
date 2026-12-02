---
title: "Playlist recommendation"
summary: "Comparing retrieval and recommendation strategies for natural-language playlist requests and seed-track continuation."
category: "Applied ML"
domain: "applied"
status: "Course project"
affiliation: "Carnegie Mellon University"
dates: "2026"
role: "Collaborative ML in Practice project"
index_title: "Projects"
index_url: "/projects/"
featured: false
priority: 8
diagram: "retrieval"
diagram_alt: "A natural-language request or seed tracks feed retrieval and ranking to produce a playlist."
caption: "Conceptual recommendation pipeline. No participant data, service credentials, or measured ranking results are shown."
evidence: "Retrieval design and ranking evaluation."
links: [{"label": "Code", "url": "https://github.com/k-rt-k/mlip"}]
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-contribution","title":"My contribution"},{"id":"evaluation","title":"Evaluation"}]
slug: "playlist-recommendation"
permalink: "/projects/playlist-recommendation/"
---

## Problem

A playlist request can express a mood or activity without naming a track. A continuation request starts with known tracks but leaves the desired direction implicit. These are different recommendation problems, and a method that performs well on one may not transfer to the other.

The collaborative ML in Practice project studies natural-language and seed-conditioned music recommendation through baseline comparisons and ranking evaluation.

## Approach

The project compares item co-occurrence, platform suggestions, prompt-conditioned retrieval, and language-model-driven recommendations. The co-occurrence baseline ranks candidates using their frequency alongside seed tracks and excludes those seeds from the returned recommendations.

Request-only and seed-only evaluation make the information available to each method explicit. The repository also contains broader audio/text retrieval experiments; those components are part of the team project.

## My contribution

I contributed evaluation, the co-occurrence baseline, prompt-conditioned retrieval experiments, and experiment analysis. My focus was making comparisons interpretable: what information does each method receive, and what does a ranking metric actually reward?

The original repository provides the [co-occurrence implementation](https://github.com/k-rt-k/mlip/blob/main/baselines/cooccurrence.py) and [ranking metrics](https://github.com/k-rt-k/mlip/blob/main/evaluation/metrics.py), alongside the team's other methods and experiments.

## Evaluation

The evaluation code includes precision, recall, mean average precision, NDCG, hit rate, and R-precision at specified cutoffs. Each answers a different question about the retrieved list.

Offline overlap with a reference playlist is an imperfect proxy for musical usefulness. A plausible, diverse recommendation may be absent from that reference. Ranking metrics therefore provide evidence about a defined retrieval task, rather than a complete measure of listener satisfaction.
