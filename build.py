#!/usr/bin/env python3
"""Build index.html for the MoodSwaps site from data/catalog.json and data/story.json.

Usage:  python3 build.py
Edit texts, prices and products in the JSON files, then re-run this script.
"""
import json
import pathlib
from html import escape as e

ROOT = pathlib.Path(__file__).parent
catalog = json.loads((ROOT / "data/catalog.json").read_text())
story = json.loads((ROOT / "data/story.json").read_text())

INSTAGRAM_HANDLE = "la.fanka"
INSTAGRAM_URL = f"https://www.instagram.com/{INSTAGRAM_HANDLE}/"
INSTAGRAM_DM = f"https://ig.me/m/{INSTAGRAM_HANDLE}"
EMAIL = "hello@moodswaps.com"
SITE_URL = "https://moodswaps.com"

IG_ICON = (
    '<svg class="ig" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" '
    'fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.2" fill="none" '
    'stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>'
)
MAIL_ICON = (
    '<svg class="ig" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3" '
    'fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linejoin="round"/></svg>'
)


def sewing_button(label, cls=""):
    return (
        f'<span class="sew-btn {cls}" aria-hidden="true"><span class="holes"><i></i><i></i><i></i><i></i></span>'
        f'<b>{e(str(label))}</b></span>'
    )


def product_card(item, coll, idx):
    data = {
        "id": item["id"],
        "title": item["title"],
        "sub": item["sub"],
        "price": item["price"],
        "desc": item["desc"],
        "images": item["images"],
        "options": item["options"],
        "collection": coll["title"],
    }
    tilt = ["-1.6deg", "1.2deg", "-0.6deg", "1.8deg"][idx % 4]
    more = f'<span class="more-pics">+{len(item["images"]) - 1} photos</span>' if len(item["images"]) > 1 else ""
    opts = " · ".join(f'{len(o["values"])} {o["name"].lower()}s' for o in item["options"])
    return f"""
      <article class="card" style="--tilt:{tilt}">
        <button class="card__hit" type="button" data-product='{e(json.dumps(data, ensure_ascii=False))}'
          aria-label="Order {e(item['title'])}, €{item['price']}">
          <span class="card__img"><img src="{e(item['images'][0])}" alt="{e(item['title'])} — {e(item['sub'])}" loading="lazy" width="900" height="900">{more}</span>
          <span class="card__body">
            <span class="card__title">{e(item['title'])}</span>
            <span class="card__sub">{e(item['sub'])}{(' · ' + e(opts)) if opts else ''}</span>
          </span>
          <span class="tag" aria-hidden="true"><span>€{item['price']}</span></span>
          <span class="card__cta">Order <span aria-hidden="true">→</span></span>
        </button>
      </article>"""


def collection_section(coll, n):
    cards = "".join(product_card(it, coll, i) for i, it in enumerate(coll["items"]))
    return f"""
  <section class="coll coll--{coll['color']}" id="{coll['id']}" aria-labelledby="{coll['id']}-h">
    <div class="wrap">
      <header class="coll__head">
        {sewing_button(f"0{n}", "sew-btn--lg")}
        <div>
          <p class="kicker">{e(coll['kicker'])} · {e(coll['title'])}</p>
          <h2 id="{coll['id']}-h">{e(coll['headline'])}</h2>
          <p class="lede">{e(coll['intro'])}</p>
        </div>
      </header>
      <div class="grid">{cards}
      </div>
    </div>
  </section>"""


cols = catalog["collections"]
beanie = catalog["beanie"]
collections_html = "".join(collection_section(c, i + 1) for i, c in enumerate(cols))

carousel = "".join(
    f'<figure class="polaroid" style="--r:{r}"><img src="{e(src)}" alt="Kate and Anna wearing MoodSwaps" loading="lazy"></figure>'
    for src, r in zip(story["story"]["carousel"], ["-3deg", "2deg", "-1deg", "3deg", "-2deg", "1.5deg"])
)

steps = "".join(
    f"""
      <li class="step">
        {sewing_button(i + 1)}
        <figure class="step__img"><img src="{e(s['img'])}" alt="{e(s['title'])}" loading="lazy"></figure>
        <div class="step__text"><h3>{e(s['title'])}</h3><p>{e(s['text'])}</p></div>
      </li>"""
    for i, s in enumerate(story["process"]["steps"])
)

nav_links = "".join(f'<a href="#{c["id"]}">{e(c["title"].replace("Moodswaps ", ""))}</a>' for c in cols)

html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MoodSwaps — Clothing made to be played with</title>
<meta name="description" content="Interactive wearables for curious little hands and bold self-expression. Handmade by Kate, tested by Anna. Order on Instagram @{INSTAGRAM_HANDLE} or at {EMAIL}.">
<link rel="canonical" href="{SITE_URL}/">
<meta property="og:title" content="MoodSwaps — Clothing made to be played with">
<meta property="og:description" content="Interactive wearables for curious little hands and bold self-expression.">
<meta property="og:image" content="{SITE_URL}/img/story/image.jpg">
<meta property="og:type" content="website">
<meta name="theme-color" content="#FFF6E9">
<link rel="icon" href="img/brand/favicon.png">
<link rel="apple-touch-icon" href="img/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Caveat:wght@500;700&family=DM+Sans:opsz,wght@9..40,400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body data-mood="zip">
<a class="skip" href="#main">Skip to content</a>

<header class="top">
  <div class="wrap top__in">
    <a class="logo" href="#top" aria-label="MoodSwaps home"><img src="img/brand/logo.png" alt="MoodSwaps" width="800" height="185"></a>
    <nav class="nav" aria-label="Main">{nav_links}<a href="#beanies">Beanies</a><a href="#gifts">Gifts</a><a href="#story">Story</a></nav>
    <a class="btn btn--ink btn--sm" href="{INSTAGRAM_DM}" target="_blank" rel="noopener">{IG_ICON}<span>Order</span></a>
  </div>
</header>

<main id="main">
  <section class="hero" id="top">
    <div class="wrap hero__in">
      <div class="hero__copy">
        <p class="kicker">Interactive wearables · handmade</p>
        <h1>Clothing made to be <span class="swap" aria-live="polite"><span class="swap__word">zipped</span></span> with.</h1>
        <p class="lede">Interactive wearables for curious little hands and bold self-expression.</p>
        <div class="moods" role="group" aria-label="Pick a mood">
          <button type="button" class="mood" data-mood="zip" aria-pressed="true">Zip</button>
          <button type="button" class="mood" data-mood="click" aria-pressed="false">Click</button>
          <button type="button" class="mood" data-mood="lace" aria-pressed="false">Lace</button>
          <button type="button" class="mood" data-mood="button" aria-pressed="false">Button</button>
        </div>
        <div class="hero__cta">
          <a class="btn btn--accent" href="#kids">Meet the monsters</a>
          <a class="btn btn--ghost" href="#order">How to order</a>
        </div>
      </div>
      <div class="hero__art">
        <figure class="patch patch--main"><img src="img/story/image.jpg" alt="MoodSwaps Monsters busy skills collection: Zippy, Click, Lacey and Buttons T-shirts" width="1400" height="932"></figure>
        <figure class="patch patch--side"><img src="img/story/chatgpt-image-apr-15-2026-12-09-14-pm.jpg" alt="Hairstyles hoody with lace hair" loading="lazy"></figure>
        <img class="sticker" src="img/brand/monster-square.jpg" alt="" aria-hidden="true">
        <p class="scribble" aria-hidden="true">swap me!</p>
      </div>
    </div>
  </section>

  <div class="marquee" aria-hidden="true"><div class="marquee__track">
    <span>Zip</span><span>Click</span><span>Lace</span><span>Button</span><span>Swap</span><span>Play</span>
    <span>Zip</span><span>Click</span><span>Lace</span><span>Button</span><span>Swap</span><span>Play</span>
  </div></div>
{collections_html}

  <section class="coll coll--red beanies" id="beanies" aria-labelledby="beanies-h">
    <div class="wrap beanies__in">
      <div class="beanies__copy">
        <p class="kicker">New · {e(beanie['title'])}</p>
        <h2 id="beanies-h">One beanie is cozy.<br>A beanie you can restyle is a whole personality.</h2>
        <p>Let's be honest: a single beanie with nothing to swap, snap or stick on is just… a bit boring. So every MoodSwaps beanie is made to be dressed up with swappable decorations — little characters, bows, pom-poms, and whatever else your mood is asking for today.</p>
        <ul class="ticks">
          <li><b>€{beanie['price']}</b> — knitted beanie + 2 swappable decorations</li>
          <li><b>€{beanie['extra']}</b> — every extra decoration</li>
          <li>Adult &amp; kids sizes · made to order by hand</li>
        </ul>
        <p class="note">Real photos of Kate &amp; Anna in their beanies are coming soon. Until then — sketch your dream beanie →</p>
      </div>

      <div class="builder" aria-label="Dream beanie builder">
        <div class="builder__stage">
          <svg class="beanie-svg" viewBox="0 0 320 300" role="img" aria-label="Your dream beanie sketch">
            <g class="deco deco--pompom" data-deco="Pom-pom">
              <circle cx="160" cy="46" r="30" fill="var(--deco-pom)"/>
              <circle cx="146" cy="38" r="9" fill="#fff" opacity=".35"/>
            </g>
            <path d="M48 196 C48 110 98 66 160 66 C222 66 272 110 272 196 Z" fill="var(--hat)"/>
            <g stroke="rgba(0,0,0,.12)" stroke-width="4" fill="none" stroke-linecap="round">
              <path d="M90 190 C92 140 110 100 140 80"/><path d="M130 190 C130 140 140 100 155 72"/>
              <path d="M190 190 C190 140 180 100 165 72"/><path d="M230 190 C228 140 210 100 180 80"/>
            </g>
            <rect x="34" y="186" width="252" height="70" rx="22" fill="var(--hat)"/>
            <rect x="34" y="186" width="252" height="70" rx="22" fill="rgba(0,0,0,.1)"/>
            <g stroke="rgba(0,0,0,.14)" stroke-width="5" stroke-linecap="round">
              <path d="M60 198v46M84 198v46M108 198v46M132 198v46M156 198v46M180 198v46M204 198v46M228 198v46M252 198v46"/>
            </g>
            <g class="deco deco--monster" data-deco="Monster">
              <circle cx="160" cy="140" r="38" fill="#2F7FE0"/>
              <circle cx="146" cy="132" r="11" fill="#fff"/><circle cx="174" cy="132" r="11" fill="#fff"/>
              <circle cx="148" cy="134" r="5" fill="#1F1A2E"/><circle cx="172" cy="134" r="5" fill="#1F1A2E"/>
              <path d="M144 156 Q160 170 176 156" stroke="#1F1A2E" stroke-width="4" fill="#E8423F" stroke-linecap="round"/>
              <circle cx="132" cy="108" r="6" fill="#F59B23"/><circle cx="188" cy="108" r="6" fill="#F59B23"/>
            </g>
            <g class="deco deco--bow" data-deco="Bow">
              <path d="M232 120 L262 100 L262 140 Z" fill="var(--deco-bow)"/>
              <path d="M232 120 L202 100 L202 140 Z" fill="var(--deco-bow)"/>
              <circle cx="232" cy="120" r="9" fill="var(--deco-bow)" stroke="rgba(0,0,0,.18)" stroke-width="3"/>
            </g>
            <g class="deco deco--flower" data-deco="Flower">
              <g fill="#FFC425"><circle cx="86" cy="118" r="11"/><circle cx="104" cy="126" r="11"/><circle cx="100" cy="146" r="11"/><circle cx="80" cy="148" r="11"/><circle cx="72" cy="130" r="11"/></g>
              <circle cx="88" cy="135" r="8" fill="#E8423F"/>
            </g>
            <g class="deco deco--star" data-deco="Star">
              <path d="M222 170 l7 14 15 2 -11 10 3 15 -14 -7 -14 7 3 -15 -11 -10 15 -2z" fill="#FFC425" stroke="rgba(0,0,0,.15)" stroke-width="2"/>
            </g>
          </svg>
          <p class="builder__price" aria-live="polite"><span class="js-price">€{beanie['price']}</span><small class="js-price-note">beanie + 2 decorations</small></p>
        </div>

        <div class="builder__controls">
          <fieldset>
            <legend>Beanie colour</legend>
            <div class="swatches">
              <label><input type="radio" name="hat" value="Tomato red" data-c="#E8423F" checked><span style="--c:#E8423F"></span><em>Tomato</em></label>
              <label><input type="radio" name="hat" value="Mustard" data-c="#E9A93A"><span style="--c:#E9A93A"></span><em>Mustard</em></label>
              <label><input type="radio" name="hat" value="Sage" data-c="#8DB58F"><span style="--c:#8DB58F"></span><em>Sage</em></label>
              <label><input type="radio" name="hat" value="Lilac" data-c="#B79AE0"><span style="--c:#B79AE0"></span><em>Lilac</em></label>
              <label><input type="radio" name="hat" value="Navy" data-c="#2E3A6B"><span style="--c:#2E3A6B"></span><em>Navy</em></label>
              <label><input type="radio" name="hat" value="Cream" data-c="#EFE3CC"><span style="--c:#EFE3CC"></span><em>Cream</em></label>
            </div>
          </fieldset>
          <fieldset>
            <legend>Swappable decorations</legend>
            <div class="chips">
              <label><input type="checkbox" name="deco" value="Monster" checked><span>Monster</span></label>
              <label><input type="checkbox" name="deco" value="Pom-pom" checked><span>Pom-pom</span></label>
              <label><input type="checkbox" name="deco" value="Bow"><span>Bow</span></label>
              <label><input type="checkbox" name="deco" value="Flower"><span>Flower</span></label>
              <label><input type="checkbox" name="deco" value="Star"><span>Star</span></label>
            </div>
          </fieldset>
          <fieldset>
            <legend>Size</legend>
            <div class="chips">
              <label><input type="radio" name="bsize" value="Adult" checked><span>Adult</span></label>
              <label><input type="radio" name="bsize" value="Kids"><span>Kids</span></label>
            </div>
          </fieldset>
          <label class="field">Anything else? <small>(other characters, colours, ideas…)</small>
            <textarea name="bnotes" rows="2" maxlength="400" placeholder="e.g. a tiny orange monster with one eye"></textarea>
          </label>
          <div class="pair">
            <button type="button" class="btn btn--ink js-beanie-order" data-via="instagram">{IG_ICON}<span>Order on Instagram</span></button>
            <button type="button" class="btn btn--ghost js-beanie-order" data-via="email">{MAIL_ICON}<span>Order by email</span></button>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="story" id="story" aria-labelledby="story-h">
    <div class="wrap story__in">
      <figure class="polaroid polaroid--big"><img src="{e(story['story']['main'])}" alt="Kate and Anna" loading="lazy"><figcaption>Kate &amp; Anna</figcaption></figure>
      <div class="story__text">
        <p class="kicker">The story</p>
        <h2 id="story-h">{e(story['story']['heading'])}</h2>
        <div class="story__body">{story['story']['body']}</div>
        <p class="hand">{e(story['story']['ending'])}</p>
      </div>
    </div>
    <div class="reel" tabindex="0" aria-label="Photos of Kate and Anna wearing MoodSwaps">{carousel}</div>
  </section>

  <section class="process" id="process" aria-labelledby="process-h">
    <div class="wrap">
      <header class="process__head">
        <p class="kicker">How it's made</p>
        <h2 id="process-h">{e(story['process']['headline'])}</h2>
        <p class="lede">{e(story['process']['sub'])}</p>
      </header>
      <ol class="steps">{steps}
      </ol>
      <p class="closing">{e(story['process']['closing'])}</p>
    </div>
  </section>

  <section class="workshop" id="gifts" aria-labelledby="gifts-h">
    <div class="wrap">
      <header class="workshop__head">
        <p class="kicker">Custom gifts · the workshop</p>
        <h2 id="gifts-h">Got an idea? I've got a whole workshop.</h2>
        <p class="lede">Here's a little secret: behind MoodSwaps there's a studio full of toys for grown-ups. So if you're hunting for a gift nobody else on the planet will have — for your friends, your family, your favourite people — I'm in.</p>
      </header>

      <ul class="tools" aria-label="What's in the workshop">
        <li class="tool" style="--t:-2deg;--c:var(--red)"><b>Laser engraver &amp; cutter</b><span>Wood, leather, acrylic — zap, and it's yours.</span></li>
        <li class="tool" style="--t:1.5deg;--c:var(--blue)"><b>Embroidery machine</b><span>Stitch-by-stitch magic that survives a hundred washes.</span></li>
        <li class="tool" style="--t:-1deg;--c:var(--green)"><b>Cricut</b><span>Vinyl cut to the millimetre, layered like a cake.</span></li>
        <li class="tool" style="--t:2deg;--c:var(--orange)"><b>Heat press</b><span>Press it, set it, wear it forever.</span></li>
        <li class="tool" style="--t:-1.5deg;--c:var(--purple)"><b>Screenprinting kit</b><span>Ink, frames and just the right amount of mess.</span></li>
        <li class="tool" style="--t:1deg;--c:#E9A100"><b>Knitting machine</b><span>Cranks out cosy beanies and miles of i-cord.</span></li>
        <li class="tool tool--big" style="--t:-.8deg"><b>+ a wild imagination &amp; a huge urge to create</b><span>The most important tool in the studio. Never switched off.</span></li>
      </ul>

      <div class="ways">
        <article class="way">
          <p class="way__n">You dream it</p>
          <h3>I make it real.</h3>
          <p>Already picturing the perfect gift? Tell me about it — I'll figure out how to bring it to life.</p>
        </article>
        <article class="way">
          <p class="way__n">No idea yet?</p>
          <h3>I'll dream something up.</h3>
          <p>Tell me who it's for and what makes them smile. I'll come up with something they'll never forget.</p>
        </article>
        <article class="way way--star">
          <p class="way__n">Or even better…</p>
          <h3>Let's make it together!</h3>
          <p>Come over to my studio and we'll create your gift side by side. You bring the idea, I bring the machines — and you leave with something you made with your own hands.</p>
        </article>
      </div>

      <div class="workshop__cta">
        <a class="btn btn--accent btn--xl" href="{INSTAGRAM_DM}" target="_blank" rel="noopener">{IG_ICON}<span>Tell me on Instagram</span></a>
        <a class="btn btn--ghost btn--xl" href="mailto:{EMAIL}?subject=Custom%20gift%20idea">{MAIL_ICON}<span>{EMAIL}</span></a>
        <p class="hand">psst… the weirder the idea, the better!</p>
      </div>
    </div>
  </section>

  <section class="order" id="order" aria-labelledby="order-h">
    <div class="wrap">
      <p class="kicker">How to order</p>
      <h2 id="order-h">Everything is made to order — just message me.</h2>
      <ol class="howto">
        <li>{sewing_button(1)}<h3>Pick your piece</h3><p>Tap any product, choose the options and add your wishes.</p></li>
        <li>{sewing_button(2)}<h3>Send it your way</h3><p>Email it to <b>{EMAIL}</b> in one tap, or paste it into a DM to <b>@{INSTAGRAM_HANDLE}</b> on Instagram.</p></li>
        <li>{sewing_button(3)}<h3>Made by hand</h3><p>I'll confirm the details and the price, then make it just for you.</p></li>
      </ol>
      <div class="order__cta">
        <a class="btn btn--accent btn--xl" href="{INSTAGRAM_DM}" target="_blank" rel="noopener">{IG_ICON}<span>Message @{INSTAGRAM_HANDLE}</span></a>
        <a class="btn btn--ghost btn--xl" href="mailto:{EMAIL}?subject=MoodSwaps%20order">{MAIL_ICON}<span>{EMAIL}</span></a>
      </div>
    </div>
  </section>
</main>

<footer class="foot">
  <div class="wrap foot__in">
    <img src="img/brand/logo.png" alt="MoodSwaps" width="200" height="46" loading="lazy">
    <p>Clothing made to be played with.<br>Imagined by human. Designed with AI. Made by hand.</p>
    <div class="foot__links">
      <a class="foot__ig" href="{INSTAGRAM_URL}" target="_blank" rel="noopener">{IG_ICON}<span>@{INSTAGRAM_HANDLE}</span></a>
      <a class="foot__ig" href="mailto:{EMAIL}">{MAIL_ICON}<span>{EMAIL}</span></a>
    </div>
    <p class="foot__small">© 2026 MoodSwaps</p>
  </div>
</footer>

<dialog class="sheet" id="order-dialog" aria-labelledby="sheet-title">
  <form method="dialog" class="sheet__close"><button aria-label="Close">×</button></form>
  <div class="sheet__media">
    <img class="sheet__img" alt="">
    <div class="sheet__thumbs"></div>
  </div>
  <div class="sheet__body">
    <p class="kicker sheet__coll"></p>
    <h2 id="sheet-title" class="sheet__title"></h2>
    <p class="sheet__sub"></p>
    <p class="sheet__price"></p>
    <p class="sheet__desc"></p>
    <div class="sheet__opts"></div>
    <label class="field">Size, colour or other wishes
      <textarea class="sheet__notes" rows="2" maxlength="400" placeholder="e.g. size 98/104, blue laces"></textarea>
    </label>
    <div class="msg">
      <p class="msg__label">Your order message</p>
      <pre class="msg__text"></pre>
    </div>
    <div class="pair">
      <button type="button" class="btn btn--ink js-send" data-via="instagram">{IG_ICON}<span>Instagram</span></button>
      <button type="button" class="btn btn--ghost js-send" data-via="email">{MAIL_ICON}<span>Email</span></button>
    </div>
    <p class="sheet__hint">Email opens with your order already written. For Instagram we copy the message for you — just paste and send.</p>
  </div>
</dialog>

<div class="toast" role="status" aria-live="polite"></div>

<script>window.MOODSWAPS = {{ dm: {json.dumps(INSTAGRAM_DM)}, email: {json.dumps(EMAIL)}, handle: {json.dumps(INSTAGRAM_HANDLE)}, beaniePrice: {beanie['price']}, extraPrice: {beanie['extra']} }};</script>
<script src="app.js" defer></script>
</body>
</html>
"""

(ROOT / "index.html").write_text(html)
print("index.html written,", len(html) // 1024, "KB")
