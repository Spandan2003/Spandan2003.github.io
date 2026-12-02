---
title: "Playlist recommendation"
summary: "Comparing retrieval and recommendation strategies for natural-language playlist requests and seed-track continuation."
category: "Applied ML"
domain: "applied"
status: "Course project"
affiliation: "Carnegie Mellon University"
dates: "2026"
role: "ML in Practice project"
index_title: "Projects"
index_url: "/projects/"
featured: false
priority: 8
diagram: "retrieval"
diagram_alt: "A natural-language request or seed tracks feed retrieval and ranking to produce a playlist."
caption: "Conceptual recommendation pipeline. No participant data, service credentials, or measured ranking results are shown."
evidence: "Retrieval design and ranking evaluation."
links: []
sections: [{"id":"problem","title":"Problem"},{"id":"approach","title":"Approach"},{"id":"my-contribution","title":"My contribution"},{"id":"evaluation","title":"Evaluation"}]
slug: "playlist-recommendation"
permalink: "/projects/playlist-recommendation/"
---

## Problem

A playlist request can express a mood or activity without naming a track. A continuation request starts with known tracks but leaves the desired direction implicit. These are different recommendation problems, and a method that performs well on one may not transfer to the other.

## Approach

The project compares item co-occurrence, platform suggestions, and language-model-driven recommendations. It also explores audio/text embedding retrieval, aggregation of seed-track representations, and early or late fusion of recommendation signals.

## My contribution

I built and benchmarked recommendation baselines and designed offline evaluation protocols for request-only and seed-only settings. The goal was to make the comparison interpretable: what information does each method receive, and what does a ranking metric actually reward?

## Evaluation

The evaluation design considers recall, mean average precision, NDCG, hit rate, and R-precision at multiple cutoffs. Each answers a different question about the retrieved list.

Offline overlap with a reference playlist is an imperfect proxy for musical usefulness. A plausible, diverse recommendation may be absent from that reference. The project therefore treats ranking metrics as evidence about a defined retrieval task, rather than a complete measure of listener satisfaction.
