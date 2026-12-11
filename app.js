/* MoodSwaps — mood switcher, beanie builder and Instagram order sheet. */
(() => {
  const cfg = window.MOODSWAPS;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* ---------- toast ---------- */
  const toastEl = $('.toast');
  let toastTimer;
  const toast = (msg) => {
    toastEl.textContent = msg;
    toastEl.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('is-on'), 4200);
  };

  /* ---------- mood switcher ---------- */
  const words = { zip: 'zipped', click: 'clicked', lace: 'laced', button: 'buttoned' };
  const wordEl = $('.swap__word');
  const setMood = (mood) => {
    document.body.dataset.mood = mood;
    $$('.mood').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.mood === mood)));
    wordEl.classList.remove('is-in');
    wordEl.classList.add('is-out');
    setTimeout(() => {
      wordEl.textContent = words[mood];
      wordEl.classList.remove('is-out');
      wordEl.classList.add('is-in');
    }, 200);
  };
  $$('.mood').forEach((b) => b.addEventListener('click', () => { setMood(b.dataset.mood); stopAuto(); }));
  // gentle auto-swap until the visitor picks a mood themselves
  const order = Object.keys(words);
  let auto = matchMedia('(prefers-reduced-motion: reduce)').matches ? null : setInterval(() => {
    const next = order[(order.indexOf(document.body.dataset.mood) + 1) % order.length];
    setMood(next);
  }, 3200);
  function stopAuto() { if (auto) { clearInterval(auto); auto = null; } }
  $('.sticker')?.addEventListener('click', () => {
    stopAuto();
    setMood(order[(order.indexOf(document.body.dataset.mood) + 1) % order.length]);
  });

  /* ---------- clipboard + Instagram ---------- */
  async function copy(text) {
    try { await navigator.clipboard.writeText(text); return true; } catch {
      const ta = Object.assign(document.createElement('textarea'), { value: text });
      ta.style.cssText = 'position:fixed;opacity:0';
      document.body.append(ta); ta.select();
      let ok = false; try { ok = document.execCommand('copy'); } catch { /* ignore */ }
      ta.remove(); return ok;
    }
  }
  async function sendToInstagram(text) {
    const ok = await copy(text);
    toast(ok ? 'Message copied — paste it in the Instagram chat 💌' : 'Opening Instagram… please type your order there');
    window.open(cfg.dm, '_blank', 'noopener');
  }
  function sendByEmail(text, subject) {
    const body = text.replace(/^Hi Kate!/, 'Hi Kate,');
    location.href = `mailto:${cfg.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    toast(`Opening your email app — or write to ${cfg.email}`);
  }
  const send = (via, text, subject) => (via === 'email' ? sendByEmail(text, subject) : sendToInstagram(text));

  /* ---------- order sheet ---------- */
  const dlg = $('#order-dialog');
  let current = null;

  function buildMessage() {
    if (!current) return '';
    const parts = $$('.sheet__opts select', dlg).map((s) => `${s.name}: ${s.value}`);
    const notes = $('.sheet__notes', dlg).value.trim();
    let msg = `Hi Kate! I'd like to order:\n• ${current.title} (${current.sub}) — €${current.price}`;
    if (parts.length) msg += `\n• ${parts.join(', ')}`;
    if (notes) msg += `\n• Wishes: ${notes}`;
    return msg + '\n\nFound you on moodswaps.com ✨';
  }
  const refreshMsg = () => { $('.msg__text', dlg).textContent = buildMessage(); };

  function showImage(i) {
    const img = $('.sheet__img', dlg);
    img.src = current.images[i];
    img.alt = `${current.title} — photo ${i + 1}`;
    $$('.sheet__thumbs button', dlg).forEach((b, j) => b.setAttribute('aria-current', String(i === j)));
  }

  function openSheet(p) {
    current = p;
    $('.sheet__coll', dlg).textContent = p.collection;
    $('.sheet__title', dlg).textContent = p.title;
    $('.sheet__sub', dlg).textContent = p.sub;
    $('.sheet__price', dlg).textContent = `€${p.price}`;
    $('.sheet__desc', dlg).textContent = p.desc || '';
    $('.sheet__notes', dlg).value = '';

    const thumbs = $('.sheet__thumbs', dlg);
    thumbs.replaceChildren(...(p.images.length > 1 ? p.images.map((src, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', `Show photo ${i + 1}`);
      b.innerHTML = `<img src="${src}" alt="">`;
      b.addEventListener('click', () => showImage(i));
      return b;
    }) : []));
    showImage(0);

    const opts = $('.sheet__opts', dlg);
    opts.replaceChildren(...p.options.map((o) => {
      const label = document.createElement('label');
      label.textContent = o.name;
      const sel = document.createElement('select');
      sel.name = o.name;
      o.values.forEach((v) => sel.add(new Option(v, v)));
      sel.addEventListener('change', () => {
        refreshMsg();
        if (o.name === 'Design' && p.images.length > 1) showImage(Math.min(o.values.indexOf(sel.value), p.images.length - 1));
      });
      label.append(sel);
      return label;
    }));

    refreshMsg();
    dlg.showModal();
  }

  $$('[data-product]').forEach((el) => el.addEventListener('click', () => openSheet(JSON.parse(el.dataset.product))));
  $('.sheet__notes', dlg).addEventListener('input', refreshMsg);
  $$('.js-send', dlg).forEach((b) => b.addEventListener('click', () =>
    send(b.dataset.via, buildMessage(), `MoodSwaps order: ${current.title}`)));
  dlg.addEventListener('click', (ev) => { if (ev.target === dlg) dlg.close(); }); // click on backdrop

  /* ---------- beanie builder ---------- */
  const svg = $('.beanie-svg');
  if (svg) {
    const priceEl = $('.js-price');
    const noteEl = $('.js-price-note');
    const decos = () => $$('input[name="deco"]:checked').map((i) => i.value);

    const update = () => {
      const hat = $('input[name="hat"]:checked');
      svg.style.setProperty('--hat', hat.dataset.c);
      // keep light decorations visible on light hats
      svg.style.setProperty('--deco-pom', hat.value === 'Cream' ? '#E8423F' : '#FFF6E9');
      svg.style.setProperty('--deco-bow', hat.value === 'Lilac' ? '#2F7FE0' : '#8E5BD6');
      const on = decos();
      $$('.deco', svg).forEach((g) => g.classList.toggle('is-off', !on.includes(g.dataset.deco)));
      const extra = Math.max(0, on.length - 2);
      priceEl.textContent = `€${cfg.beaniePrice + extra * cfg.extraPrice}`;
      noteEl.textContent = extra
        ? `beanie + 2 decorations + ${extra} extra × €${cfg.extraPrice}`
        : 'beanie + 2 decorations';
    };
    $$('.builder input').forEach((i) => i.addEventListener('change', update));
    update();

    $$('.js-beanie-order').forEach((btn) => btn.addEventListener('click', () => {
      const on = decos();
      const extra = Math.max(0, on.length - 2);
      const total = cfg.beaniePrice + extra * cfg.extraPrice;
      const notes = $('textarea[name="bnotes"]').value.trim();
      let msg = `Hi Kate! I'd like to order a Dream Beanie:\n• Size: ${$('input[name="bsize"]:checked').value}`
        + `\n• Colour: ${$('input[name="hat"]:checked').value}`
        + `\n• Decorations: ${on.length ? on.join(', ') : 'not sure yet — help me choose!'}`;
      if (notes) msg += `\n• Ideas: ${notes}`;
      msg += `\n• Estimated price: €${total}${extra ? ` (incl. ${extra} extra decoration${extra > 1 ? 's' : ''})` : ''}`;
      send(btn.dataset.via, msg + '\n\nFound you on moodswaps.com ✨', 'MoodSwaps order: Dream Beanie');
    }));
  }
})();
