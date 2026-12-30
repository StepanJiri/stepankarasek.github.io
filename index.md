---
layout: default
title: Blog
---

<section class="featured-posts">
  <p class="last-post" id="last-post" data-date="{{ site.posts.first.date | date_to_xmlschema }}">Your browser or its settings can't show the time since the last post.</p>
  <style>.last-post { margin: 0 0 1rem; font-size: 0.85rem; color: var(--muted); text-align: right; }</style>
  <script>
  (function () {
    var el = document.getElementById('last-post');
    var then = new Date(el.getAttribute('data-date'));
    if (isNaN(then)) return;
    var now = new Date();
    var days = Math.max(0, Math.round((new Date(now.getFullYear(), now.getMonth(), now.getDate()) - new Date(then.getFullYear(), then.getMonth(), then.getDate())) / 86400000));
    el.textContent = 'Last post ' + (days === 0 ? 'today' : days === 1 ? 'yesterday' : days + ' days ago');
  })();
  </script>
  {% for post in site.posts limit:5 %}
    <article class="full-post">
      <div class="post-content">
        <h2 class="article-title">
          <a href="{{ post.url | relative_url }}">{{ post.title }}</a>{% if post.favorite %} <span class="fav-star" title="Favorite">&#9733;</span>{% endif %}
        </h2>
        
        <p class="post-meta">
          <button type="button" class="post-date" aria-expanded="false" data-date="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%B %-d, %Y" }}</button>
        </p>

        {{ post.content }}
      </div>
    </article>
    {% unless forloop.last %}<hr class="post-divider" />{% endunless %}
  {% endfor %}
</section>

{% if site.posts.size > 5 %}
<div id="more-posts-list"></div>

{% for post in site.posts offset:5 %}
<template class="more-post">
  <hr class="post-divider" />
  <article class="full-post">
    <div class="post-content">
      <h2 class="article-title">
        <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
      </h2>

      <p class="post-meta">
        <button type="button" class="post-date" aria-expanded="false" data-date="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%B %-d, %Y" }}</button>
      </p>

      {{ post.content }}
    </div>
  </article>
</template>
{% endfor %}

<p class="show-more-wrap"><button type="button" id="show-more" class="show-more" hidden>Show 10 more posts</button></p>

<script>
(function () {
  var STEP = 10;
  var list = document.getElementById('more-posts-list');
  var btn = document.getElementById('show-more');
  if (!list || !btn || !('content' in document.createElement('template'))) return;
  var items = Array.prototype.slice.call(document.querySelectorAll('template.more-post'));
  var shown = 0;
  btn.hidden = items.length === 0;
  function label() {
    var left = items.length - shown;
    if (left <= 0) { btn.hidden = true; return; }
    var n = Math.min(STEP, left);
    btn.textContent = 'Show ' + n + ' more post' + (n === 1 ? '' : 's');
  }
  btn.addEventListener('click', function () {
    items.slice(shown, shown + STEP).forEach(function (t) {
      list.appendChild(document.importNode(t.content, true));
    });
    shown = Math.min(shown + STEP, items.length);
    label();
  });
  label();
})();
</script>
{% endif %}

<div class="blog-archive-link">
  <a href="{{ '/blog/' | relative_url }}">View all posts in Blog Archive</a>
</div>

<p class="rss-link"><a href="{{ '/feed.xml' | relative_url }}">RSS</a></p>
