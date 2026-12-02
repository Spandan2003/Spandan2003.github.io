---
layout: page
title: Projects
eyebrow: Models, methods & implementation
description: Engineering work and research projects, from quantized training systems to decision-focused forecasting.
permalink: /projects/
---
<div data-filter-group>
<div class="filter-controls" role="group" aria-label="Filter projects by domain" hidden>
<button type="button" data-filter="all" aria-pressed="true">All work</button>
<button type="button" data-filter="time-series" aria-pressed="false">Time series</button>
<button type="button" data-filter="llm" aria-pressed="false">LLM / NLP</button>
<button type="button" data-filter="systems" aria-pressed="false">ML systems</button>
<button type="button" data-filter="applied" aria-pressed="false">Applied ML</button>
</div>
<p class="filter-status sr-only" data-filter-status role="status" aria-live="polite"></p>
<div class="work-grid" id="systems">{% assign ordered = site.work | sort: 'priority' %}{% for work in ordered %}{% include work-card.html work=work %}{% endfor %}</div>
</div>
<section class="subheading" aria-labelledby="archive"><h2 id="archive">Earlier work</h2><p class="section-subtitle">Selected undergraduate projects and public artifacts.</p>
<div class="archive-grid">{% for item in site.data.archive %}<article class="archive-item"><img src="{{ item.image | relative_url }}" alt="{{ item.alt | escape }}" width="76" height="64" loading="lazy"><div><h3>{{ item.title }}</h3><p>{{ item.summary }}</p><div class="card-links">{% for link in item.links %}<a href="{{ link.url | relative_url }}">{{ link.label }}<span class="sr-only">: {{ item.title }}</span></a>{% endfor %}</div></div></article>{% endfor %}</div></section>
