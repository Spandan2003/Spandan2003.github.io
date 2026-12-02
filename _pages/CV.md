---
layout: page
title: CV & background
eyebrow: Academic & professional background
description: View or download my current CV, with details of my education, research, and engineering experience.
permalink: /CV/
---
{% if site.data.profile.cv_pdf %}
<p><a class="button" href="{{ site.data.profile.cv_pdf | relative_url }}" download>Download CV (PDF)</a></p>
<iframe class="cv-preview" src="{{ site.data.profile.cv_pdf | relative_url }}#view=FitH" title="Spandan Anaokar — curriculum vitae"></iframe>
<p class="cv-preview-note">If the preview is unavailable, <a href="{{ site.data.profile.cv_pdf | relative_url }}">open the CV directly (PDF)</a>.</p>
{% else %}
<p>For a current CV, please get in touch.</p><p><a class="button" href="mailto:{{ site.data.profile.email }}?subject=CV%20request">Request current CV</a></p>
{% endif %}
<div class="prose">
<h2>Education</h2>{% include education.html %}
<h2>Explore my background</h2><ul><li><a href="{{ '/experience/' | relative_url }}">Research, industry, and teaching experience</a></li><li><a href="{{ '/publications/' | relative_url }}">Publications and preprints</a></li><li><a href="{{ '/projects/' | relative_url }}">Technical projects and case studies</a></li></ul>
</div>
