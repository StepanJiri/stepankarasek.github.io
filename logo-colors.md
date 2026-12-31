---
layout: default
title: Logo
permalink: /logo/
---
# Logo

<style>
main{width:100%}
.color-row{display:flex;align-items:center;gap:1rem;margin:0 0 .75rem}
.color-box{flex:1;height:4rem;padding:0;border:1px solid var(--muted);border-radius:8px;cursor:pointer;-webkit-appearance:none;appearance:none;-webkit-tap-highlight-color:transparent;-webkit-touch-callout:none;-webkit-user-select:none;user-select:none;transform:translateZ(0)}
.color-box:focus{outline:none}
.color-box:focus-visible{outline:2px solid var(--fg);outline-offset:3px}
.color-row code{flex:0 0 5.5rem;font-size:1rem}
.logo-box{overflow:hidden;border:1px solid var(--muted);border-radius:8px;margin:0 0 1rem}
.logo-mark{display:block;width:100%;height:auto}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.downloads{display:flex;flex-wrap:wrap;gap:.75rem;margin:0 0 1.5rem}
.downloads a{flex:1 1 10rem;padding:.75rem 1rem;text-align:center;font-weight:700;color:var(--fg);background:var(--card-bg);border:1px solid var(--muted);border-radius:8px}
</style>

## Logo Colors

<div class="color-row">
<button type="button" class="color-box" style="background:#ff9640" data-copy="#FF9640" aria-label="Copy orange, #FF9640"></button>
<code>#FF9640</code>
</div>
<div class="color-row">
<button type="button" class="color-box" style="background:#fff" data-copy="#FFFFFF" aria-label="Copy white, #FFFFFF"></button>
<code>#FFFFFF</code>
</div>
<span id="copy-status" class="sr-only" role="status"></span>

<div class="logo-box">
<svg class="logo-mark" viewBox="0 0 8 8" shape-rendering="crispEdges" role="img" aria-label="Rubicon Revisited logo: four orange and four white stripes, starting with orange">
<rect width="8" height="8" fill="#fff"/>
<path fill="#ff9640" d="M0 0h8v1H0zM0 2h8v1H0zM0 4h8v1H0zM0 6h8v1H0z"/>
</svg>
</div>

<div class="downloads">
<a href="/assets/Favicon/rubicon-logo.png" download="rubicon-logo.png">Download PNG</a>
<a href="/assets/Favicon/rubicon-logo.svg" download="rubicon-logo.svg">Download SVG</a>
</div>

<p><a href="/portfolio/">Back to Portfolio</a></p>

<script>
document.querySelectorAll('.color-box').forEach(function (box) {
  var text = box.nextElementSibling, timer;
  box.addEventListener('click', function () {
    var code = box.dataset.copy, status = document.getElementById('copy-status');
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
