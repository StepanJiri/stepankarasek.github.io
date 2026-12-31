---
layout: default
title: Logo
permalink: /logo/
---
# Logo

<style>
main{width:100%}
.color-row{display:flex;align-items:center;gap:.5rem;margin:0 0 .75rem}
.color-box{flex:1;height:4rem;border:1px solid var(--muted);border-radius:8px;pointer-events:none}
.color-code{flex:0 0 7rem;height:4rem;padding:0;font:inherit;text-align:center;color:var(--fg);background:none;border:0;cursor:pointer;-webkit-appearance:none;appearance:none;-webkit-tap-highlight-color:transparent;-webkit-user-select:none;user-select:none}
.color-code:focus{outline:none}
.color-code:focus-visible{outline:2px solid var(--fg);border-radius:8px}
.color-code code{font-size:1rem}
.logo-box{overflow:hidden;border:1px solid var(--muted);border-radius:8px;margin:0 0 1rem}
.logo-mark{display:block;width:100%;height:auto}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.downloads a{text-decoration:underline}
</style>

## Logo Colors

<div class="color-row">
<div class="color-box" style="background:#ff9640" role="img" aria-label="Orange"></div>
<button type="button" class="color-code" data-copy="#FF9640" aria-label="Copy #FF9640"><code>#FF9640</code></button>
</div>
<div class="color-row">
<div class="color-box" style="background:#fff" role="img" aria-label="White"></div>
<button type="button" class="color-code" data-copy="#FFFFFF" aria-label="Copy #FFFFFF"><code>#FFFFFF</code></button>
</div>
<span id="copy-status" class="sr-only" role="status"></span>

## Logo

<div class="logo-box">
<svg class="logo-mark" viewBox="0 0 8 8" shape-rendering="crispEdges" role="img" aria-label="Rubicon Revisited logo: four orange and four white stripes, starting with orange">
<rect width="8" height="8" fill="#fff"/>
<path fill="#ff9640" d="M0 0h8v1H0zM0 2h8v1H0zM0 4h8v1H0zM0 6h8v1H0z"/>
</svg>
</div>

<p class="downloads">You can download the logo as <a href="/assets/Favicon/rubicon-logo.png" download="rubicon-revisited-logo.png">PNG</a> or as <a href="/assets/Favicon/rubicon-logo.svg" download="rubicon-revisited-logo.svg">SVG</a>.</p>

<script>
document.querySelectorAll('.color-code').forEach(function (btn) {
  var text = btn.firstElementChild, timer;
  btn.addEventListener('click', function () {
    var code = btn.dataset.copy, status = document.getElementById('copy-status');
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
