# Prototype shell

A starting point for a test prototype in one file. Copy it, replace the screens, keep the instruments. It uses nothing from the network.

How it works:
- Each screen is a `<section data-screen="name">`. `go('name')` shows it and records the change.
- Any element with `data-go="name"` navigates on tap. Any element with `data-out` shows the neutral out-of-scope message.
- `state` holds everything the participant enters. `reset()` clears it and returns to the first screen.
- Moderator controls: triple-tap the top left corner (or press `Shift+I`) to open the info screen, which has `Reset` and `Export log`; with a keyboard, `Shift+R` resets and `Shift+L` exports the log as a JSON file. Export the log before resetting: a reset starts a new log.
- The log records screen changes, taps on named elements, field changes (the field's name and length, never the text) and validation errors.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Prototype</title>
<style>
  :root { --color-surface:#fff; --color-text:#111827; --color-action:#2563eb; --space-4:16px; --radius:10px; }
  * { box-sizing:border-box; }
  html, body { margin:0; height:100%; font:16px/1.5 system-ui, sans-serif; color:var(--color-text); background:var(--color-surface);
               -webkit-tap-highlight-color:transparent; overscroll-behavior:none; }
  section[data-screen] { display:none; min-height:100%; padding:calc(var(--space-4) + env(safe-area-inset-top)) var(--space-4) var(--space-4); }
  section[data-screen].on { display:block; }
  button { font:inherit; min-height:48px; padding:0 20px; border:0; border-radius:var(--radius); background:var(--color-action); color:#fff; }
  input { font:inherit; width:100%; min-height:48px; padding:0 12px; border:1px solid #6b7280; border-radius:var(--radius); }
  .error { color:#b91c1c; }
  #toast { position:fixed; left:16px; right:16px; bottom:calc(16px + env(safe-area-inset-bottom)); padding:12px 16px; border-radius:var(--radius);
           background:#111827; color:#fff; display:none; }
  #corner { position:fixed; top:0; left:0; width:56px; height:56px; z-index:9; }
</style>
</head>
<body>
<div id="corner" aria-hidden="true"></div>

<section data-screen="start">
  <h1>Refund an order</h1>
  <button data-go="reason" data-name="start-refund">Start a refund</button>
  <p><a href="#" data-out data-name="help">Help</a></p>
</section>

<section data-screen="reason">
  <h1>Why are you returning it?</h1>
  <label for="reason">Reason</label>
  <input id="reason" name="reason" autocomplete="off">
  <p class="error" id="reason-error" role="alert"></p>
  <button id="send" data-name="send-refund">Send request</button>
  <p><a href="#" data-go="start" data-name="back">Back</a></p>
</section>

<section data-screen="done">
  <h1>Request sent</h1>
  <p>We will answer within 2 working days.</p>
</section>

<section data-screen="info">
  <h1>Prototype</h1>
  <p id="build"></p>
  <button id="export" data-name="export-log">Export log</button>
  <button id="reset" data-name="reset">Reset</button>
  <p><a href="#" data-go="start" data-name="close-info">Close</a></p>
</section>

<div id="toast" role="status"></div>

<script>
  var BUILD = 'refund-test-a · 2026-01-15';
  var FIRST = 'start';
  var state = {}, log = [], t0 = Date.now(), current = null;

  function record(type, detail) { log.push({ t: Date.now() - t0, screen: current, type: type, detail: detail || '' }); }
  function go(name) {
    var all = document.querySelectorAll('section[data-screen]');
    for (var i = 0; i < all.length; i++) all[i].classList.toggle('on', all[i].getAttribute('data-screen') === name);
    current = name; window.scrollTo(0, 0); record('screen', name);
  }
  function toast(text) {
    var el = document.getElementById('toast'); el.textContent = text; el.style.display = 'block';
    clearTimeout(toast.timer); toast.timer = setTimeout(function () { el.style.display = 'none'; }, 2500);
  }
  function reset() {
    state = {}; record('reset');
    var fields = document.querySelectorAll('input, textarea, select');
    for (var i = 0; i < fields.length; i++) fields[i].value = '';
    var errs = document.querySelectorAll('.error'); for (var j = 0; j < errs.length; j++) errs[j].textContent = '';
    log = []; t0 = Date.now(); go(FIRST);
  }
  function exportLog() {
    var blob = new Blob([JSON.stringify({ build: BUILD, exported: new Date().toISOString(), events: log }, null, 2)], { type: 'application/json' });
    var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'prototype-log-' + Date.now() + '.json';
    document.body.appendChild(a); a.click(); a.remove();
  }

  document.addEventListener('click', function (e) {
    var el = e.target.closest('[data-go], [data-out], [data-name]'); if (!el) return;
    if (el.hasAttribute('data-name')) record('tap', el.getAttribute('data-name'));
    if (el.hasAttribute('data-out')) { e.preventDefault(); toast('Not part of this test'); }
    if (el.hasAttribute('data-go')) { e.preventDefault(); go(el.getAttribute('data-go')); }
  });
  document.addEventListener('change', function (e) {
    if (e.target.name) { state[e.target.name] = e.target.value; record('input', e.target.name + ' · ' + e.target.value.length + ' characters'); }
  });
  document.addEventListener('keydown', function (e) {
    if (!e.shiftKey || /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.key === 'R') reset(); if (e.key === 'L') exportLog(); if (e.key === 'I') go('info');
  });
  var taps = [];
  document.getElementById('corner').addEventListener('click', function () {
    var now = Date.now(); taps = taps.filter(function (t) { return now - t < 800; }); taps.push(now);
    if (taps.length >= 3) { taps = []; go('info'); }
  });
  document.getElementById('export').addEventListener('click', exportLog);
  document.getElementById('reset').addEventListener('click', reset);

  // screen logic of this prototype
  document.getElementById('send').addEventListener('click', function () {
    var value = document.getElementById('reason').value.trim();
    if (!value) { document.getElementById('reason-error').textContent = 'Tell us why you are returning it'; record('error', 'reason empty'); return; }
    state.reason = value; go('done');
  });

  document.getElementById('build').textContent = 'Build ' + BUILD + ' · this is a prototype for a user test.';
  go(FIRST);
</script>
</body>
</html>
```

Notes:
- On the info screen, `Close` returns to the start without clearing anything; `Reset` clears the state and the log.
- Keep script to plain functions like these, so that anyone on the team can change a screen an hour before a session.
- Embed images as data URIs or inline SVG, so that the file still works when it is sent by itself.
