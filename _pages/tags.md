---
permalink: /tags/
title: "标签"
layout: archive
---

{% assign tags_max = 0 %}
{% for tag in site.tags %}
  {% if tag[1].size > tags_max %}{% assign tags_max = tag[1].size %}{% endif %}
{% endfor %}

<ul class="taxonomy__index">
  {% for i in (1..tags_max) reversed %}
    {% for tag in site.tags %}
      {% if tag[1].size == i %}
        <li><a href="#{{ tag[0] | slugify }}"><strong>{{ tag[0] }}</strong> <span class="taxonomy__count">{{ i }}</span></a></li>
      {% endif %}
    {% endfor %}
  {% endfor %}
</ul>

{% for tag in site.tags %}
  {% assign slug = tag[0] | slugify %}
  <section id="{{ slug }}" class="taxonomy__section">
    <h2 class="archive__subtitle">{{ tag[0] }}</h2>
    <div class="entries-list">
      {% for post in tag[1] %}
        {% include archive-single.html type="list" %}
      {% endfor %}
    </div>
    <a href="#page-title" class="back-to-top">返回顶部 &uarr;</a>
  </section>
{% endfor %}
