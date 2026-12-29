---
layout: default
title: Logo Colors
permalink: /logo/
---
# Logo Colors

<style>
.logo-mark{display:block;width:100%;max-width:16rem;height:auto;margin:1.5rem auto;border:1px solid var(--muted)}
.color-row{display:flex;width:100%;min-height:5rem;margin:0 0 .75rem;padding:0;overflow:hidden;font:inherit;text-align:left;color:var(--fg);background:var(--card-bg);border:1px solid var(--muted);border-radius:8px;cursor:pointer}
.color-row > span{flex:1;min-width:0}
.color-row .color-text{align-self:center;padding:.5rem 1rem}
.color-text small{display:block;color:var(--muted)}
</style>

<svg class="logo-mark" viewBox="0 0 8 8" shape-rendering="crispEdges" role="img" aria-label="Rubicon Revisited logo: four orange and four white stripes, starting with orange">
<rect width="8" height="8" fill="#fff"/>
<path fill="#ff9640" d="M0 0h8v1H0zM0 2h8v1H0zM0 4h8v1H0zM0 6h8v1H0z"/>
</svg>

<button type="button" class="color-row" data-copy="#FF9640">
<span style="background:#ff9640" aria-hidden="true"></span>
<span class="color-text"><strong>Orange</strong><br><code>#FF9640</code><small>Tap to copy</small></span>
</button>
<button type="button" class="color-row" data-copy="#FFFFFF">
<span style="background:#fff" aria-hidden="true"></span>
<span class="color-text"><strong>White</strong><br><code>#FFFFFF</code><small>Tap to copy</small></span>
</button>
<p id="copy-status" class="caption" role="status"></p>

<script>
document.querySelectorAll('.color-row').forEach(function (row) {
  var hint = row.querySelector('small'), timer;
  row.addEventListener('click', function () {
    var code = row.dataset.copy, status = document.getElementById('copy-status');
    function done(ok) {
      hint.textContent = ok ? 'Copied!' : 'Could not copy';
      status.textContent = ok ? code + ' copied' : 'Could not copy ' + code;
      clearTimeout(timer);
      timer = setTimeout(function () { hint.textContent = 'Tap to copy'; status.textContent = ''; }, 2000);
    }
    if (!navigator.clipboard) return done(false);
    navigator.clipboard.writeText(code).then(function () { done(true); }, function () { done(false); });
  });
});
</script>

[Back to Portfolio](/portfolio/)
