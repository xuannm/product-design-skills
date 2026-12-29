# 24 fragments of web pages

## S01
```html
<style>
  .ref {
    color: #0000ee;
    text-decoration: underline;
    cursor: pointer;
  }
</style>
See [<span class="ref" onclick="location.href='https://act-rules.github.io/'" role="bibliographic-reference lnik"
  >ACT rules</span
>].
```

## S02
```html
<ul role="menu">
  <li role="menuitemcheckbox" aria-checked="true">
    <input type="checkbox" checked />
    Sort by Last Modified
  </li>
</ul>
```

## S03
```html
<nav role="presentation" aria-label="global">
  <a href="https://act-rules.github.io/" aria-label="ACT rules">ACT rules</a>
</nav>
```

## S04
```html
<html lang="fr" xml:lang="en"></html>
```

## S05
```html
<html lang="en">
  <head>
    <title>Page with some content</title>
    <style>
      body {
        transform: rotate(2.5deg);
        padding: 2rem;
        width: min(100vw, 100vh);
        height: min(100vw, 100vh);
      }

      @media (orientation: landscape) {
        body {
          transform: rotate(92.5deg);
          position: absolute;
          right: 0px;
        }
      }
    </style>
  </head>
  <body>
    Page Content
  </body>
</html>
```

## S06
```html
<a aria-label="1a" href="#">1</a>
```

## S07
```html
<p style="letter-spacing: normal !important">
  The toy brought back fond memories of being lost in the rain forest.
</p>
```

## S08
```html
<html lang="nl">
  <head>
    <title>Met de kippen op stok</title>
  </head>
  <body>
    <blockquote>
      <p>"Hij ging met de kippen op stok"</p>
    </blockquote>
    <p lang="en">
      <span lang="fr">The Dutch phrase</span> "Hij ging met de kippen op stok"
      <span lang="fr"
        >literally translates into "He went to roost with the chickens", but it means that he went to bed early.</span
      >
    </p>
  </body>
</html>
```

## S09
```html
<div style="overflow: hidden; height: 1.5em; font-size: 16px;">
  Once upon a midnight dreary, while I pondered, weak and weary, Over many a quaint and curious volume of forgotten
  lore. While I nodded, nearly napping, suddenly there came a tapping.
</div>
```

## S10
```html
<head>
  <meta http-equiv="refresh" content="0: https://w3.org" />
  <meta http-equiv="refresh" content="72001; https://w3.org" />
</head>
```

## S11
```html
<a href="https://www.w3.org/WAI" role="none"> </a>
```

## S12
```html
<div role="textbox" aria-required="undefined" aria-label="A required textbox"></div>
```

## S13
```html
<h1 id="bananas">I like bananas</h1>
<p aria-labelledby="Bananas">🧑 ❤️ 🍌🍌</p>
```

## S14
```html
<form>
  <fieldset>
    <legend>Shipping</legend>
    <label for="shippingName">Name</label>
    <input type="text" id="shippingName" required />
    <label for="shippingAddress">Address</label>
    <input type="text" id="shippingAddress" required />
  </fieldset>
  <fieldset>
    <legend>Billing</legend>
    <label for="billingName">Name</label>
    <input type="text" id="billingName" />
    <label for="billingAddress">Address</label>
    <input type="text" id="billingAddress" />
  </fieldset>
  <span id="error">All required fields must be filled.<br />Please fill Name.<br />Please fill Address</span><br />
  <input type="button" value="Submit" />
</form>
```

## S15
```html
<p style="line-height: normal !important; max-width: 200px;">
  The toy brought back fond memories of being lost in the rain forest.
</p>
```

## S16
```html
<table>
  <tr>
    <th id="headerOfColumn1">Projects</th>
    <th id="headerOfColumn2">Objective</th>
  </tr>
  <tr>
    <td headers="headOfColumn1">15%</td>
    <td headers="headOfColumn2">10%</td>
  </tr>
</table>
```

## S17
```html
<div role="list">
  <div aria-live="polite">
    <div role="listitem">List item 1</div>
    <div role="listitem">List item 2</div>
  </div>
</div>
```

## S18
```html
<main>Lorem ipsum...</main>
<div
  role="scrollbar"
  aria-controls="content-1 content-2"
  aria-orientation="vertical"
  aria-valuemax="100"
  aria-valuemin="0"
  aria-valuenow="25"
></div>
```

## S19
```html
<html>
  <head>
    <title></title>
  </head>
  <body>
    <title>Title of the page.</title>
  </body>
</html>
```

## S20
```html
<p>Best W3C logo:</p>
<svg viewBox="0 0 512 512">
  <path
    d="M108.4 0h23v22.8h21.2V0h23v69h-23V46h-21v23h-23.2M206 23h-20.3V0h63.7v23H229v46h-23M259.5 0h24.1l14.8 24.3L313.2 0h24.1v69h-23V34.8l-16.1 24.8l-16.1-24.8v34.2h-22.6M348.7 0h23v46.2h32.6V69h-55.6"
  />
  <path fill="#e44d26" d="M107.6 471l-33-370.4h362.8l-33 370.2L255.7 512" />
  <path fill="#f16529" d="M256 480.5V131H404.3L376 447" />
  <path
    fill="#ebebeb"
    d="M142 176.3h114v45.4h-64.2l4.2 46.5h60v45.3H154.4M156.4 336.3H202l3.2 36.3 50.8 13.6v47.4l-93.2-26"
  />
  <path fill="#fff" d="M369.6 176.3H255.8v45.4h109.6M361.3 268.2H255.8v45.4h56l-5.3 59-50.7 13.6v47.2l93-25.8" />
</svg>
```

## S21
```html
<html>
  <head>
    <title>Simple page showing random text</title>
    <meta name="viewport" content="maximum-scale=invalid" />
  </head>
  <body>
    <p>
      Lorem ipsum
    </p>
  </body>
</html>
```

## S22
```html
<html lang="eng">
  <body>
    <p lang="en">I love ACT rules!</p>
  </body>
</html>
```

## S23
```html
<div role="switch">
  Toggle me
</div>
```

## S24
```html
<div id="label">Name</div>
<svg id="label">
  <text x="0" y="15">City</text>
</svg>

<input aria-labelledby="label" type="text" name="city" />
```
