---
layout: page
title: CV & background
eyebrow: Academic & professional background
description: Education, research experience, and contact information for requesting a current CV.
permalink: /CV/
---
<div class="prose">
{% if site.data.profile.cv_pdf %}<p><a class="button" href="{{ site.data.profile.cv_pdf | relative_url }}">Download CV (PDF)</a></p>{% else %}<p>For a current CV, please get in touch.</p><p><a class="button" href="mailto:{{ site.data.profile.email }}?subject=CV%20request">Request current CV</a></p>{% endif %}
<h2>Education</h2>{% include education.html %}
<h2>Explore my background</h2><ul><li><a href="{{ '/experience/' | relative_url }}">Research, industry, and teaching experience</a></li><li><a href="{{ '/publications/' | relative_url }}">Publications and preprints</a></li><li><a href="{{ '/projects/' | relative_url }}">Technical projects and case studies</a></li></ul>
</div>
