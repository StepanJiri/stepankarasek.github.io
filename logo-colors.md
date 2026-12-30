---
layout: default
title: Logo Colors
permalink: /logo/
---
# Logo Colors

<style>
main{width:100%}
.color-row{display:flex;align-items:center;gap:1rem;width:100%;margin:0 0 .75rem;padding:0;font:inherit;text-align:left;color:var(--fg);background:none;border:0;cursor:pointer;-webkit-appearance:none;appearance:none;-webkit-tap-highlight-color:transparent;-webkit-touch-callout:none;-webkit-user-select:none;user-select:none}
.color-row:focus{outline:none}
.color-row:focus-visible code{outline:2px solid var(--fg);outline-offset:4px}
.color-box{flex:1;height:4rem;border:1px solid var(--muted);border-radius:8px}
.color-row code{flex:0 0 5.5rem;font-size:1rem}
.logo-box{overflow:hidden;border:1px solid var(--muted);border-radius:8px;margin:0 0 1rem}
.logo-mark{display:block;width:100%;height:auto}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
</style>

<button type="button" class="color-row" data-copy="#FF9640" aria-label="Copy orange, #FF9640">
<span class="color-box" style="background:#ff9640"></span>
<code>#FF9640</code>
</button>
<button type="button" class="color-row" data-copy="#FFFFFF" aria-label="Copy white, #FFFFFF">
<span class="color-box" style="background:#fff"></span>
<code>#FFFFFF</code>
</button>
<span id="copy-status" class="sr-only" role="status"></span>

## Logo

<div class="logo-box">
<svg class="logo-mark" viewBox="0 0 8 8" shape-rendering="crispEdges" role="img" aria-label="Rubicon Revisited logo: four orange and four white stripes, starting with orange">
<rect width="8" height="8" fill="#fff"/>
<path fill="#ff9640" d="M0 0h8v1H0zM0 2h8v1H0zM0 4h8v1H0zM0 6h8v1H0z"/>
</svg>
</div>

<p><a href="/portfolio/">Back to Portfolio</a></p>

<script>
document.querySelectorAll('.color-row').forEach(function (row) {
  var text = row.querySelector('code'), timer;
  row.addEventListener('click', function () {
    var code = row.dataset.copy, status = document.getElementById('copy-status');
    function done(ok) {
      text.textContent = ok ? 'Copied' : 'Error';
      status.textContent = ok ? code + ' copied' : 'Could not copy ' + code;
      clearTimeout(timer);
      timer = setTimeout(function () { text.textContent = code; status.textContent = ''; }, 1500);
    }
    if (!navigator.clipboard) return done(false);
    navigator.clipboard.writeText(code).then(function () { done(true); }, function () { done(false); });
  });
});
</script>
