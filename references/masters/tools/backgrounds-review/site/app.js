/* Backgrounds review, Fantasy RPG Weapon Pack 2.
   Shows every effect, background and set-reveal picture of the three sets and collects Brandon's picks:
   per set, backgrounds for the whole set and backgrounds for single "special" weapons.
   Picks live in memory and in the page address (no storage). */
(function () {
  'use strict';

  var D = window.BG_DATA;
  var SET_KEYS = D.sets.map(function (s) { return s.key; });
  var SET_NAME = {};
  D.sets.forEach(function (s) { SET_NAME[s.key] = s.name; });
  var byCode = {};
  D.items.forEach(function (it) { byCode[it.c] = it; });
  var WEAPON = {};
  SET_KEYS.forEach(function (k) { D.weapons[k].forEach(function (w) { WEAPON[w.c] = w; }); });

  var KINDS = {
    reveal: { tag: 'Whole set', title: 'Whole-set backgrounds',
      note: 'The six weapons on the stage with the background switched on. These were made as set reveals.' },
    fx: { tag: 'One weapon', title: 'One-weapon backgrounds and effects',
      note: 'One weapon on the stage with something happening behind or around it.' },
    seq: { tag: 'Storyboard', title: 'Storyboards and comparison sheets',
      note: 'Several frames on one sheet: how a background opens and closes, or a few options side by side.' },
    off: { tag: 'Effects off', title: 'Effects off, for comparison',
      note: 'The same shots with nothing switched on, so you can see what each background adds. Not something to pick.' }
  };
  var START_NOTE = {
    SW: 'Your picks of December 4 carry the mark "Your pick": SWFX41 behind the scythe and SW207 behind the whole set. The rest is as it was: what you liked, then the sheets the Generations chat put forward on December 2.',
    BD: 'Your picks of December 4 carry the mark "Your pick": BDBG4B behind the whole set and BDBG15 behind the Eclipse staff, the main weapon. You asked for a cooler-looking aurora in BDBG4, with the floor reflections kept: BDBG4A and BDBG4B stand next to it, two strengths of that one change. At 1:41 PM you picked BDBG4B, the larger one; it replaces BDBG4, your pick of 12:53 PM. After them come the other fourteen options of December 4, then what was here before: BDFX2, which you liked, and the Generations chat\'s sheets. The weapons in the BDBG pictures are stand-ins.',
    TR: 'Your picks of December 4 carry the mark "Your pick": TR274 behind the whole set, and TRFX74, its top right panel, behind the Harvest moon sabre. The rest is as it was: what you liked, then the Generations chat\'s sheets and finalists.'
  };
  var FILTERS = [
    { id: 'all', label: 'All' },
    { id: 'start', label: 'Start here' },
    { id: 'reveal', label: 'Whole set' },
    { id: 'fx', label: 'One weapon' },
    { id: 'seq', label: 'Storyboards' },
    { id: 'picked', label: 'Picked' },
    { id: 'sl', label: 'Shortlist' },
    { id: 'off', label: 'Effects off' }
  ];
  var ICON = {
    set: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 16 5-5 4 4 3-3 6 6"/></svg>',
    sp: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 2.7 5.8 6.3.8-4.6 4.4 1.2 6.3L12 17.2 6.4 20.3l1.2-6.3L3 9.6l6.3-.8z"/></svg>',
    x: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    up: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>'
  };

  var state = { set: D.open || 'SW', filter: 'all', q: '', order: 'new', size: 'm' };
  var picks = {};
  SET_KEYS.forEach(function (k) { picks[k] = { set: [], sp: [] }; });
  var viewList = [];          // codes in the order they are on screen
  var viewer = { list: [], i: 0 };
  var chooserCode = null;

  function el(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function num(code) { return parseInt(code.replace(/^[A-Z]+/, ''), 10); }

  /* ---------- Picks ---------- */
  function hasSet(code) { return picks[byCode[code].s].set.indexOf(code) !== -1; }
  function spIndex(code) {
    var a = picks[byCode[code].s].sp;
    for (var i = 0; i < a.length; i++) if (a[i].c === code) return i;
    return -1;
  }
  function countSet(k) { return picks[k].set.length + picks[k].sp.length; }
  function countAll() { return SET_KEYS.reduce(function (n, k) { return n + countSet(k); }, 0); }

  function toggleSet(code) {
    var a = picks[byCode[code].s].set, i = a.indexOf(code);
    if (i === -1) a.push(code); else a.splice(i, 1);
    sync();
  }
  function toggleSpecial(code) {
    var i = spIndex(code);
    if (i !== -1) { picks[byCode[code].s].sp.splice(i, 1); sync(); return; }
    openChooser(code);
  }
  function addSpecial(code, weapon) {
    if (spIndex(code) === -1) picks[byCode[code].s].sp.push({ c: code, w: weapon || '' });
    sync();
  }

  function flagText(code) { return flagParts(code).join(' + '); }
  function flagParts(code) {
    var it = byCode[code], parts = [];
    var i = picks[it.s].set.indexOf(code);
    if (i !== -1) parts.push(picks[it.s].set.length > 1 ? (i === 0 ? 'Set background, top choice' : 'Set background, choice ' + (i + 1)) : 'Set background');
    var j = spIndex(code);
    if (j !== -1) {
      var w = picks[it.s].sp[j].w;
      parts.push(w ? 'For the ' + WEAPON[w].n : 'For a special weapon');
    }
    return parts;
  }

  function picksText() {
    var out = ['Fantasy RPG Weapon Pack 2 - my background picks', ''];
    SET_KEYS.forEach(function (k) {
      out.push(SET_NAME[k]);
      if (!picks[k].set.length) out.push('- Set background: none picked');
      picks[k].set.forEach(function (c, i) {
        out.push('- Set background' + (i ? ', choice ' + (i + 1) : '') + ': ' + c + ' ' + byCode[c].n);
      });
      if (!picks[k].sp.length) out.push('- Special weapon: none picked');
      picks[k].sp.forEach(function (p) {
        out.push('- Special weapon: ' + p.c + ' ' + byCode[p.c].n + ', ' +
          (p.w ? 'behind ' + p.w + ' ' + WEAPON[p.w].n : 'weapon not said yet'));
      });
      out.push('');
    });
    return out.join('\n').replace(/\n+$/, '\n');
  }

  /* Picks in the page address, so a reload of this page keeps them. */
  function encodePicks() {
    return SET_KEYS.map(function (k) {
      return picks[k].set.join('.') + '~' + picks[k].sp.map(function (p) { return p.c + '-' + p.w; }).join('.');
    }).join('|');
  }
  function decodePicks(str) {
    var parts = str.split('|');
    if (parts.length !== SET_KEYS.length) return;
    SET_KEYS.forEach(function (k, n) {
      var two = parts[n].split('~');
      (two[0] || '').split('.').forEach(function (c) {
        if (byCode[c] && byCode[c].s === k && byCode[c].k !== 'off' && picks[k].set.indexOf(c) === -1) picks[k].set.push(c);
      });
      (two[1] || '').split('.').forEach(function (pair) {
        var cw = pair.split('-'), c = cw[0], w = cw[1] || '';
        if (byCode[c] && byCode[c].s === k && byCode[c].k !== 'off' && spIndex(c) === -1) {
          picks[k].sp.push({ c: c, w: WEAPON[w] && D.weapons[k].indexOf(WEAPON[w]) !== -1 ? w : '' });
        }
      });
    });
  }
  function writeAddress() {
    /* With picks already made by Brandon in the data (D.seed), an emptied list is written too, so a reload does not bring them back. */
    var h = countAll() || D.seed ? '#p=' + encodePicks() : '#';
    try { window.history.replaceState(null, '', h); } catch (e) { /* a framed page may refuse; picks then live in memory only */ }
  }
  function readAddress() {
    var m = /[#&]p=([^&]*)/.exec(window.location.hash || '');
    if (m) { try { decodePicks(decodeURIComponent(m[1])); } catch (e) { /* ignore a broken address */ } }
    else if (D.seed) decodePicks(D.seed);
  }

  /* ---------- The list in view ---------- */
  function matches(it, words) {
    if (!words.length) return true;
    var hay = (it.c + ' ' + it.n + ' ' + (it.cap || '') + ' ' + KINDS[it.k].tag).toLowerCase();
    return words.every(function (w) { return hay.indexOf(w) !== -1; });
  }
  function ordered(list) {
    var dir = state.order === 'new' ? -1 : 1;
    return list.slice().sort(function (a, b) {
      return dir * ((a.r - b.r) || (a.c.replace(/\d+$/, '') < b.c.replace(/\d+$/, '') ? -1 : a.c.replace(/\d+$/, '') > b.c.replace(/\d+$/, '') ? 1 : 0) || (num(a.c) - num(b.c)));
    });
  }
  function inFilter(it, f) {
    if (f === 'all') return true;
    if (f === 'start') return it.st !== undefined;
    if (f === 'sl') return !!it.sl;
    if (f === 'picked') return hasSet(it.c) || spIndex(it.c) !== -1;
    return it.k === f;
  }
  function pool() {
    var words = state.q.toLowerCase().split(/\s+/).filter(Boolean);
    return D.items.filter(function (it) { return it.s === state.set && matches(it, words); });
  }
  function startGroup(items) {
    return items.filter(function (it) { return it.st !== undefined; }).sort(function (a, b) { return a.st - b.st; });
  }
  function groups() {
    var items = pool(), f = state.filter, out = [];
    if (f === 'all' || f === 'start') {
      var st = startGroup(items);
      if (st.length) out.push({ id: 'start', title: 'Start here', note: START_NOTE[state.set], items: st });
    }
    if (f === 'all' || KINDS[f]) {
      ['reveal', 'fx', 'seq', 'off'].forEach(function (k) {
        if (f !== 'all' && f !== k) return;
        var list = ordered(items.filter(function (it) { return it.k === k; }));
        if (list.length) out.push({ id: k, title: KINDS[k].title, note: KINDS[k].note, items: list });
      });
    }
    if (f === 'sl') {
      var sl = ordered(items.filter(function (it) { return it.sl; }));
      if (sl.length) out.push({ id: 'sl', title: 'The Generations chat\'s shortlist', note: 'Its judging on December 2, not your choices.', items: sl });
    }
    if (f === 'picked') {
      var p = picks[state.set], codes = p.set.concat(p.sp.map(function (x) { return x.c; }));
      var seen = {}, pk = [];
      codes.forEach(function (c) { if (!seen[c] && items.indexOf(byCode[c]) !== -1) { seen[c] = 1; pk.push(byCode[c]); } });
      if (pk.length) out.push({ id: 'picked', title: 'Your picks for ' + SET_NAME[state.set], note: 'Open My picks to change the order, change a weapon or copy the list.', items: pk });
    }
    return out;
  }

  function tagsHTML(it) {
    var t = '';
    if (it.pick) t += '<span class="tag tag--pick">Your pick</span>';
    if (it.liked) t += '<span class="tag tag--liked">You liked this</span>';
    t += '<span class="tag">' + KINDS[it.k].tag + (it.k === 'seq' && it.of ? (it.of === 'set' ? ', whole set' : ', one weapon') : '') + '</span>';
    t += '<span class="tag' + (it.rl ? ' tag--new' : '') + '">' + (it.rl || 'Round ' + it.r) + '</span>';
    if (it.sl) t += '<span class="tag">Shortlist</span>';
    if (it.flaw) t += '<span class="tag">Known flaw</span>';
    return t;
  }
  function actionsHTML(code) {
    return '<button type="button" class="btn" data-act="set" data-code="' + code + '" aria-pressed="false">' + ICON.set +
      '<span class="long">Set background</span><span class="short">Set</span></button>' +
      '<button type="button" class="btn" data-act="sp" data-code="' + code + '" aria-pressed="false">' + ICON.sp +
      '<span class="long">Special weapon</span><span class="short">Special</span></button>';
  }
  function cardHTML(it, i) {
    return '<article class="card" data-code="' + it.c + '">' +
      '<button type="button" class="card__img" data-act="open" data-i="' + i + '" aria-label="Open ' + it.c + ' large">' +
      '<img loading="lazy" decoding="async" width="720" height="402" src="./t/' + it.c + '.webp" alt="' + esc(it.c + ', ' + it.n) + '">' +
      '<span class="card__flag"></span></button>' +
      '<div class="card__body">' +
      '<p class="card__head"><span class="code">' + it.c + '</span> <span class="card__name">' + esc(it.n) + '</span></p>' +
      (it.cap ? '<p class="card__cap">' + esc(it.cap) + '</p>' : '') +
      '<div class="tags">' + tagsHTML(it) + '</div>' +
      (it.k === 'off' ? '' : '<div class="card__actions">' + actionsHTML(it.c) + '</div>') +
      '</div></article>';
  }

  function renderView() {
    var gs = groups(), html = '', n = 0;
    viewList = [];
    gs.forEach(function (g) {
      html += '<section class="group" aria-labelledby="g-' + g.id + '"><div class="group__head">' +
        '<h2 class="group__title" id="g-' + g.id + '">' + esc(g.title) + '</h2>' +
        '<span class="group__n">' + g.items.length + (g.items.length === 1 ? ' picture' : ' pictures') + '</span>' +
        '<p class="group__note">' + esc(g.note) + '</p></div><div class="grid">';
      g.items.forEach(function (it) { html += cardHTML(it, n++); viewList.push(it.c); });
      html += '</div></section>';
    });
    el('view').innerHTML = html;
    el('empty').hidden = gs.length > 0;
    paintCards();
  }

  function renderChips() {
    var items = pool();
    el('chips').innerHTML = FILTERS.map(function (f) {
      var n = f.id === 'picked' ? countSet(state.set) : items.filter(function (it) { return inFilter(it, f.id); }).length;
      return '<button type="button" class="chip" data-filter="' + f.id + '" aria-pressed="' + (state.filter === f.id) + '">' +
        f.label + ' <span class="n">' + n + '</span></button>';
    }).join('');
  }
  function renderSets() {
    el('sets').innerHTML = SET_KEYS.map(function (k) {
      var n = D.items.filter(function (it) { return it.s === k; }).length;
      return '<button type="button" role="tab" data-set="' + k + '" aria-selected="' + (state.set === k) + '"' +
        (countSet(k) ? ' class="has-picks"' : '') + '>' + SET_NAME[k] + ' <span class="n">' + n + '</span>' +
        '<span class="dot" aria-hidden="true"></span><span class="sr-only">' + (countSet(k) ? ', ' + countSet(k) + ' picked' : '') + '</span></button>';
    }).join('');
  }

  /* Bring every card, button and counter in line with the picks. */
  function paintButtons(root) {
    var bs = root.querySelectorAll('[data-act="set"], [data-act="sp"]');
    for (var i = 0; i < bs.length; i++) {
      var b = bs[i], code = b.getAttribute('data-code');
      b.setAttribute('aria-pressed', String(b.getAttribute('data-act') === 'set' ? hasSet(code) : spIndex(code) !== -1));
    }
  }
  function paintCards() {
    var cards = el('view').querySelectorAll('.card');
    for (var i = 0; i < cards.length; i++) {
      var c = cards[i], code = c.getAttribute('data-code');
      var s = hasSet(code), p = spIndex(code) !== -1;
      c.classList.toggle('is-set', s);
      c.classList.toggle('is-special', p);
      c.querySelector('.card__flag').innerHTML = s || p ? flagParts(code).map(function (t) { return '<span>' + esc(t) + '</span>'; }).join('') : '';
    }
    paintButtons(el('view'));
  }
  function sync() {
    if (state.filter === 'picked') renderView(); else paintCards();
    renderSets();
    renderChips();
    var n = countAll();
    el('picksCount').textContent = n;
    el('picksOpen').classList.toggle('has-picks', n > 0);
    el('picksOpen').setAttribute('aria-label', 'My picks, ' + n + ' picked');
    if (el('viewer').open) paintViewer();
    renderPicks();
    writeAddress();
  }

  function setSet(k) {
    if (state.set === k) return;
    state.set = k;
    document.body.setAttribute('data-set', k);
    renderSets(); renderChips(); renderView();
  }

  /* ---------- Large view ---------- */
  function openViewer(list, i) {
    viewer.list = list; viewer.i = i;
    paintViewer();
    if (!el('viewer').open) el('viewer').showModal();
    el('vClose').focus();
  }
  function paintViewer() {
    var code = viewer.list[viewer.i], it = byCode[code];
    var img = el('vImg');
    if (img.getAttribute('data-code') !== code) {
      img.setAttribute('data-code', code);
      img.src = './f/' + code + '.webp';
      img.alt = code + ', ' + it.n + (it.cap ? '. ' + it.cap : '');
      [viewer.i - 1, viewer.i + 1].forEach(function (j) {
        if (viewer.list[j]) { var pre = new Image(); pre.src = './f/' + viewer.list[j] + '.webp'; }
      });
    }
    el('vPos').textContent = (viewer.i + 1) + ' of ' + viewer.list.length + ' · ' + SET_NAME[it.s];
    el('vCode').textContent = code;
    el('vName').textContent = it.n;
    el('vTags').innerHTML = tagsHTML(it);
    el('vCap').textContent = it.cap || '';
    el('vPick').hidden = !it.pick;
    el('vPick').textContent = it.pick || '';
    el('vLiked').hidden = !it.liked;
    el('vLiked').textContent = it.liked || '';
    el('vFlaw').hidden = !it.flaw;
    el('vFlaw').innerHTML = it.flaw ? '<strong>Known flaw in this picture:</strong> ' + esc(it.flaw) : '';
    var flag = hasSet(code) || spIndex(code) !== -1 ? '<p class="note note--liked">Picked: ' + esc(flagText(code)) + '</p>' : '';
    el('vActions').innerHTML = it.k === 'off' ? '<p class="note note--flaw">An effects-off frame, shown for comparison. Not something to pick.</p>' : actionsHTML(code) + flag;
    paintButtons(el('vActions'));
    el('vOrig').href = /^https?:/.test(it.p) ? it.p : D.raw + it.p;
    el('vOrig').textContent = it.r === 4 ? 'Open the full-size original sheet' : 'Open the full-size original';
    el('vPrev').disabled = viewer.i === 0;
    el('vNext').disabled = viewer.i === viewer.list.length - 1;
  }
  function step(d) {
    var j = viewer.i + d;
    if (j < 0 || j >= viewer.list.length) return;
    viewer.i = j;
    var it = byCode[viewer.list[j]];
    if (it.s !== state.set) setSet(it.s);
    paintViewer();
  }

  /* ---------- Which weapon ---------- */
  function openChooser(code) {
    var it = byCode[code];
    chooserCode = code;
    el('chooserSub').textContent = code + ' ' + it.n + '. It plays only while that weapon is on screen.';
    el('chooserGrid').innerHTML = D.weapons[it.s].map(function (w) {
      return '<button type="button" class="weapon" data-weapon="' + w.c + '">' +
        '<img src="./w/' + w.c + '.webp" width="' + w.w + '" height="' + w.h + '" alt="">' +
        '<span>' + esc(w.n) + '</span><span class="code">' + w.c + '</span></button>';
    }).join('');
    el('chooser').showModal();
  }

  /* ---------- Picks panel ---------- */
  function pickRow(code, kind, i, n) {
    var it = byCode[code], h = '<li class="pick" data-code="' + code + '">' +
      '<img class="pick__img" data-act="peek" data-code="' + code + '" src="./t/' + code + '.webp" width="720" height="402" loading="lazy" alt="' + esc(code + ', ' + it.n) + '">' +
      '<div class="pick__text"><span class="code">' + code + '</span> ' + esc(it.n) +
      (kind === 'set' && n > 1 ? '<span class="pick__rank">' + (i === 0 ? 'Top choice' : 'Choice ' + (i + 1)) + '</span>' : '') + '</div>' +
      '<div class="pick__ctl">' +
      (kind === 'set' && i > 0 ? '<button type="button" class="iconbtn" data-act="first" data-code="' + code + '" aria-label="Make ' + code + ' the top choice">' + ICON.up + '</button>' : '') +
      '<button type="button" class="iconbtn" data-act="drop-' + kind + '" data-code="' + code + '" aria-label="Remove ' + code + '">' + ICON.x + '</button></div>';
    if (kind === 'sp') {
      var cur = picks[it.s].sp[i].w;
      h += '<label class="pick__for"><span>Behind</span><select data-act="weapon" data-code="' + code + '">' +
        '<option value=""' + (cur ? '' : ' selected') + '>Not said yet</option>' +
        D.weapons[it.s].map(function (w) {
          return '<option value="' + w.c + '"' + (cur === w.c ? ' selected' : '') + '>' + esc(w.n) + '</option>';
        }).join('') + '</select></label>';
    }
    return h + '</li>';
  }
  function renderPicks() {
    el('picksBody').innerHTML = SET_KEYS.map(function (k) {
      var p = picks[k], weapons = {};
      p.sp.forEach(function (x) { if (x.w) weapons[x.w] = 1; });
      var nw = Object.keys(weapons).length;
      return '<section class="pset" data-set="' + k + '"><h3 class="pset__name">' + SET_NAME[k] + '</h3>' +
        '<div class="slot"><p class="slot__label">Set background <span class="slot__hint">one, behind the whole set</span></p>' +
        (p.set.length ? '<ul class="slot__list">' + p.set.map(function (c, i) { return pickRow(c, 'set', i, p.set.length); }).join('') + '</ul>'
          : '<p class="slot__empty">None picked yet.</p>') +
        (p.set.length > 1 ? '<p class="slot__warn">You picked ' + p.set.length + '. The top one is taken as your choice and the rest as fallbacks. Use the arrow to change the order.</p>' : '') +
        '</div><div class="slot"><p class="slot__label">Special weapons <span class="slot__hint">the one or two you love most</span></p>' +
        (p.sp.length ? '<ul class="slot__list">' + p.sp.map(function (x, i) { return pickRow(x.c, 'sp', i, p.sp.length); }).join('') + '</ul>'
          : '<p class="slot__empty">None picked yet.</p>') +
        (nw > 2 ? '<p class="slot__warn">' + nw + ' weapons have their own background here. You said one or two; more is fine, each one adds work to the film.</p>' : '') +
        '</div></section>';
    }).join('');
    el('picksText').value = picksText();
  }
  function copyPicks() {
    var ta = el('picksText'), ok = false;
    ta.focus(); ta.select();
    try { ta.setSelectionRange(0, ta.value.length); } catch (e) { /* not every browser needs it */ }
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    function done(good) {
      el('picksStatus').textContent = good ? 'Copied. Paste it into the Building chat.'
        : 'Could not copy from here. The text is selected: press Ctrl+C, or Cmd+C on a Mac.';
    }
    if (ok) { done(true); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(ta.value).then(function () { done(true); }, function () { done(false); });
    } else done(false);
  }

  /* ---------- Events ---------- */
  function onAct(e) {
    var t = e.target.closest('[data-act]');
    if (!t) return;
    var act = t.getAttribute('data-act'), code = t.getAttribute('data-code');
    if (act === 'open') openViewer(viewList, parseInt(t.getAttribute('data-i'), 10));
    else if (act === 'set') toggleSet(code);
    else if (act === 'sp') toggleSpecial(code);
    else if (act === 'first') { var a = picks[byCode[code].s].set; a.splice(a.indexOf(code), 1); a.unshift(code); sync(); }
    else if (act === 'drop-set') toggleSet(code);
    else if (act === 'drop-sp') { picks[byCode[code].s].sp.splice(spIndex(code), 1); sync(); }
    else if (act === 'peek') {
      var all = [];
      SET_KEYS.forEach(function (k) {
        picks[k].set.forEach(function (c) { if (all.indexOf(c) === -1) all.push(c); });
        picks[k].sp.forEach(function (x) { if (all.indexOf(x.c) === -1) all.push(x.c); });
      });
      if (byCode[code].s !== state.set) setSet(byCode[code].s);
      openViewer(all, all.indexOf(code));
    }
  }
  el('view').addEventListener('click', onAct);
  el('vActions').addEventListener('click', onAct);
  el('picksBody').addEventListener('click', onAct);
  el('picksBody').addEventListener('change', function (e) {
    var t = e.target;
    if (t.getAttribute('data-act') !== 'weapon') return;
    var code = t.getAttribute('data-code');
    picks[byCode[code].s].sp[spIndex(code)].w = t.value;
    sync();
  });

  el('sets').addEventListener('click', function (e) {
    var b = e.target.closest('[data-set]');
    if (!b) return;
    setSet(b.getAttribute('data-set'));
    var top = el('content').getBoundingClientRect().top + window.scrollY - el('top').offsetHeight;
    if (window.scrollY > top + 400) window.scrollTo(0, Math.max(0, top));
  });
  el('chips').addEventListener('click', function (e) {
    var b = e.target.closest('[data-filter]');
    if (!b) return;
    state.filter = b.getAttribute('data-filter');
    renderChips(); renderView();
  });
  var searchTimer = 0;
  el('search').addEventListener('input', function () {
    window.clearTimeout(searchTimer);
    searchTimer = window.setTimeout(function () {
      state.q = el('search').value.trim();
      renderChips(); renderView();
    }, 140);
  });
  el('emptyReset').addEventListener('click', function () {
    state.q = ''; state.filter = 'all'; el('search').value = '';
    renderChips(); renderView();
  });
  function segment(id, attr, apply) {
    el(id).addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      var bs = el(id).querySelectorAll('button');
      for (var i = 0; i < bs.length; i++) bs[i].setAttribute('aria-pressed', String(bs[i] === b));
      apply(b.getAttribute(attr));
    });
  }
  segment('order', 'data-order', function (v) { state.order = v; renderView(); });
  segment('size', 'data-size', function (v) { state.size = v; document.body.setAttribute('data-size', v); });

  /* Large view */
  el('vClose').addEventListener('click', function () { el('viewer').close(); });
  el('vPrev').addEventListener('click', function () { step(-1); });
  el('vNext').addEventListener('click', function () { step(1); });
  el('viewer').addEventListener('keydown', function (e) {
    if (el('chooser').open) return;
    if (e.key === 'ArrowLeft') { step(-1); e.preventDefault(); }
    else if (e.key === 'ArrowRight') { step(1); e.preventDefault(); }
  });
  el('viewer').addEventListener('close', function () {
    var code = viewer.list[viewer.i];
    var card = code && el('view').querySelector('.card[data-code="' + code + '"] .card__img');
    if (card && !el('picks').open) card.focus({ preventScroll: false });
  });
  (function () {
    var x0 = null, y0 = null, stage = document.querySelector('.viewer__stage');
    stage.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    stage.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      x0 = null;
      if (Math.abs(dx) > 48 && Math.abs(dx) > 1.5 * Math.abs(dy)) step(dx < 0 ? 1 : -1);
    }, { passive: true });
  })();

  /* Which weapon */
  el('chooserGrid').addEventListener('click', function (e) {
    var b = e.target.closest('[data-weapon]');
    if (!b) return;
    var code = chooserCode;
    el('chooser').close();
    addSpecial(code, b.getAttribute('data-weapon'));
  });
  el('chooserLater').addEventListener('click', function () { var code = chooserCode; el('chooser').close(); addSpecial(code, ''); });
  el('chooserClose').addEventListener('click', function () { el('chooser').close(); });

  /* Picks panel */
  el('picksOpen').addEventListener('click', function () {
    el('picksStatus').textContent = '';
    el('confirm').hidden = true;
    renderPicks();
    el('picks').showModal();
    el('picksClose').focus();
  });
  el('picksClose').addEventListener('click', function () { el('picks').close(); });
  el('picksCopy').addEventListener('click', copyPicks);
  el('picksClear').addEventListener('click', function () {
    if (!countAll()) { el('picksStatus').textContent = 'Nothing is picked yet.'; return; }
    el('confirm').hidden = false;
    el('confirmNo').focus();
  });
  el('confirmNo').addEventListener('click', function () { el('confirm').hidden = true; });
  el('confirmYes').addEventListener('click', function () {
    SET_KEYS.forEach(function (k) { picks[k] = { set: [], sp: [] }; });
    el('confirm').hidden = true;
    el('picksStatus').textContent = 'All picks removed.';
    sync();
  });
  /* A click on the dimmed area outside a panel closes it. */
  ['picks', 'chooser'].forEach(function (id) {
    el(id).addEventListener('click', function (e) {
      if (e.target !== el(id)) return;
      var r = el(id).getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) el(id).close();
    });
  });

  /* Back to the top, and the part of the header that scrolls away on narrow screens */
  el('totop').addEventListener('click', function () { window.scrollTo(0, 0); });
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () { el('totop').hidden = window.scrollY < 1400; ticking = false; });
  }, { passive: true });
  function measure() {
    var top = el('top');
    if (window.matchMedia('(max-width: 1179px)').matches) {
      top.style.setProperty('--away', '0px');
      var away = el('sets').getBoundingClientRect().top - top.getBoundingClientRect().top - 8;
      top.style.setProperty('--away', Math.max(0, Math.round(away)) + 'px');
    } else top.style.removeProperty('--away');
  }
  window.addEventListener('resize', measure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);

  /* ---------- Start ---------- */
  el('totalAll').textContent = D.items.length;
  document.body.setAttribute('data-set', state.set);
  readAddress();
  renderSets(); renderChips(); renderView(); renderPicks();
  var n0 = countAll();
  el('picksCount').textContent = n0;
  el('picksOpen').classList.toggle('has-picks', n0 > 0);
  measure();
})();
