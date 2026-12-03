/* Weapon Pack 2: overnight options. A static page: no build step, nothing stored in the browser. */
(function () {
  'use strict';

  const G = window.GALLERY;
  const main = document.getElementById('main');
  if (!G || !main) return;

  // ---------------------------------------------------------------- helpers
  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));
  const ESC = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ESC[c]);
  const fmt = (n) => Number(n).toLocaleString('en-US');
  const plural = (n, one, many) => fmt(n) + ' ' + (n === 1 ? one : many);
  const raf = (fn) => window.requestAnimationFrame(fn);

  const ICONS = {
    search: '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    star: '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
    x: '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    left: '<path d="m15 18-6-6 6-6"/>',
    right: '<path d="m9 18 6-6-6-6"/>',
    zoom: '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/><path d="M11 8v6"/><path d="M8 11h6"/>',
    zoomOut: '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/><path d="M8 11h6"/>',
    external:
      '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    copy: '<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
    up: '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
    back: '<path d="m12 19-7-7 7-7"/><path d="M19 12H5"/>',
  };
  const icon = (name) =>
    '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' +
    ICONS[name] +
    '</svg>';
  $$('[data-icon]').forEach((el) => {
    el.innerHTML = icon(el.dataset.icon);
  });

  // ---------------------------------------------------------------- data
  const by = new Map();
  const pos = new Map();
  G.sheets.forEach((s, i) => {
    by.set(s.c, s);
    pos.set(s.c, i);
  });
  const setBy = {};
  G.sets.forEach((s) => {
    setBy[s.key] = s;
  });
  const groupBy = {};
  G.groups.forEach((g) => {
    groupBy[g.id] = g;
  });

  const HASH = { start: 'start', decisions: 'decisions' };
  G.sets.forEach((s) => {
    HASH[s.key] = s.slug;
  });
  const FROM_HASH = {};
  Object.keys(HASH).forEach((k) => {
    FROM_HASH[HASH[k]] = k;
  });
  // Pixel size of the full pictures on GitHub, by shape.
  const FULL = { w: [2752, 1536], t: [1536, 2752], m: [1792, 2400] };
  const KIND_LABEL = {
    look: 'First look',
    lineup: 'Line-ups',
    choose: 'Four to choose from, one sheet per kind of weapon',
    new: 'New weapon ideas',
    guns: 'Guns, three to a sheet',
    fxbase: 'Effects switched off',
    fx: 'Effects',
    seq: 'Storyboards and side-by-side sheets',
    reveal: 'Single frames',
  };

  const state = { view: 'start', q: '', order: 'new' };
  const picks = new Set();

  const bar = $('#bar');
  const qInput = $('#q');
  const live = $('#live');
  const toastEl = $('#toast');
  const picksBtn = $('#open-picks');
  const picksN = $('#picks-n');
  const picksDlg = $('#picks');
  const lb = $('#lightbox');
  const stage = $('#lb-stage');
  const scroller = $('#lb-scroll');
  const img = $('#lb-img');
  const info = $('#lb-info');
  const zoomBtn = $('#lb-zoom');
  const totop = $('#totop');

  // ---------------------------------------------------------------- tiles
  const STAR = '<span class="star__dot">' + icon('star') + '</span>';

  function shortName(s) {
    const prefix = setBy[s.s].name + ' ';
    if (s.n.indexOf(prefix) !== 0) return s.n;
    const rest = s.n.slice(prefix.length);
    return rest.charAt(0).toUpperCase() + rest.slice(1);
  }

  function tile(s, short) {
    let tags = '';
    if (s.liked) tags += '<span class="tag tag--liked">You liked this</span>';
    if (s.sl) tags += '<span class="tag">Shortlist</span>';
    if (s.flaw) tags += '<span class="tag tag--note">Flaw noted</span>';
    return (
      '<li class="tile"><button type="button" class="tile__open" data-code="' +
      s.c +
      '"><img src="t/' +
      s.c +
      '.webp" width="' +
      s.tw +
      '" height="' +
      s.th +
      '" loading="lazy" decoding="async" alt="' +
      esc(s.c + ', ' + s.n) +
      '"></button><button type="button" class="star" data-star="' +
      s.c +
      '" aria-pressed="' +
      picks.has(s.c) +
      '" aria-label="Pick ' +
      s.c +
      '">' +
      STAR +
      '</button><div class="tile__cap"><p class="tile__line"><span class="tile__code">' +
      s.c +
      '</span>' +
      esc(short ? shortName(s) : s.n) +
      '</p>' +
      (tags ? '<div class="tile__tags">' + tags + '</div>' : '') +
      '</div></li>'
    );
  }

  // One grid per run of pictures that share a shape, so every row keeps one height.
  function grids(sheets, short) {
    let out = '';
    let run = [];
    let shape = null;
    const flush = () => {
      if (run.length) out += '<ul role="list" class="grid grid--' + shape + '">' + run.join('') + '</ul>';
      run = [];
    };
    sheets.forEach((s) => {
      if (s.a !== shape) {
        flush();
        shape = s.a;
      }
      run.push(tile(s, short));
    });
    flush();
    return out;
  }

  // A set, split into its kinds and, inside a kind, into blocks of one sheet type.
  function setBlocks(key) {
    const out = [];
    G.groups.forEach((g) => {
      const blocks = [];
      let cur = null;
      let n = 0;
      G.sheets.forEach((s) => {
        if (s.s !== key || s.g !== g.id) return;
        if (!cur || cur.k !== s.k) {
          cur = { k: s.k, items: [] };
          blocks.push(cur);
        }
        cur.items.push(s);
        n += 1;
      });
      if (!n) return;
      if (state.order === 'new' && g.id !== 'looks') blocks.forEach((b) => b.items.reverse());
      out.push({ g: g, blocks: blocks, n: n });
    });
    return out;
  }

  function orderedCodes(key) {
    const out = [];
    setBlocks(key).forEach((x) => x.blocks.forEach((b) => b.items.forEach((s) => out.push(s.c))));
    return out;
  }

  // ---------------------------------------------------------------- views
  const count = (n) => ' <span class="count">' + n + '</span>';
  const sheetsOf = (codes) => (codes || []).map((c) => by.get(c)).filter(Boolean);

  // The first looks that were not taken further, split the way they were asked for.
  function otherLooks(level) {
    const F = G.firstLooks || {};
    const h = level || 'h3';
    const part = (label, codes) => {
      const sheets = sheetsOf(codes);
      if (!sheets.length) return '';
      return '<' + h + ' class="sub">' + label + count(sheets.length) + '</' + h + '>' + grids(sheets);
    };
    return (
      '<div data-scope>' +
      part('Girly', F.girly) +
      part('To go with Bardic and Trickster', F.other) +
      '</div>'
    );
  }

  function viewSet(key) {
    const st = setBy[key];
    const blocks = setBlocks(key);
    const about = st.about ? '<p class="about">' + esc(st.about) + '</p>' : '';
    // The set of first looks has one kind and no order, so it is shown without the order switch.
    if (blocks.length === 1 && blocks[0].g.id === 'looks') {
      return (
        '<section class="section section--intro"><div class="view-head"><div><h2 tabindex="-1">' +
        esc(st.name) +
        '</h2>' +
        about +
        '<p>' +
        plural(st.count, 'picture', 'pictures') +
        '. ' +
        esc(blocks[0].g.note) +
        '</p></div></div>' +
        otherLooks('h3') +
        '</section>'
      );
    }
    let html =
      '<section class="section section--intro"><div class="view-head"><div><h2 tabindex="-1">' +
      esc(st.name) +
      '</h2>' +
      about +
      '<p>' +
      fmt(st.count) +
      ' pictures. Within each kind, the ' +
      (state.order === 'new' ? 'newest' : 'oldest') +
      ' come first.</p></div><div class="seg" role="group" aria-label="Order"><button type="button" data-order="new" aria-pressed="' +
      (state.order === 'new') +
      '">Newest first</button><button type="button" data-order="old" aria-pressed="' +
      (state.order === 'old') +
      '">Oldest first</button></div></div><nav class="chips" aria-label="Jump to a kind">' +
      blocks
        .map(
          (x) =>
            '<button type="button" class="chip" data-jump="g-' +
            x.g.id +
            '">' +
            esc(x.g.title) +
            ' <span class="count">' +
            x.n +
            '</span></button>'
        )
        .join('') +
      '</nav></section>';
    blocks.forEach((x) => {
      html +=
        '<section class="group" id="g-' +
        x.g.id +
        '"><div class="group__head"><h3 tabindex="-1">' +
        esc(x.g.title) +
        '</h3> <span class="count">' +
        plural(x.n, 'picture', 'pictures') +
        '</span></div><p class="group__note">' +
        esc(x.g.note) +
        '</p>';
      x.blocks.forEach((b) => {
        if (x.blocks.length > 1) {
          html += '<h4 class="sub">' + esc(KIND_LABEL[b.k] || '') + ' <span class="count">' + b.items.length + '</span></h4>';
        }
        html += grids(b.items, true);
      });
      html += '</section>';
    });
    return html;
  }

  function viewStart() {
    const newSets = G.sets.filter((st) => st.isNew && st.project);
    const oldSets = G.sets.filter((st) => !st.isNew);
    const names = (list) => {
      const n = list.map((st) => st.name);
      return n.length > 1 ? n.slice(0, -1).join(', ') + ' and ' + n[n.length - 1] : n.join('');
    };
    const shortOf = (list) => list.reduce((n, st) => n + (G.shortlist[st.key] || []).length, 0);
    const shortBlocks = (list) =>
      list
        .map((st) => {
          const sheets = sheetsOf(G.shortlist[st.key]);
          return '<div data-scope><h3 class="sub">' + esc(st.name) + count(sheets.length) + '</h3>' + grids(sheets) + '</div>';
        })
        .join('');
    const looksLeft = sheetsOf((G.firstLooks.girly || []).concat(G.firstLooks.other || [])).length;
    const jumps = [
      ['s-new', 'Three new packs'],
      ['s-projects', 'Two projects'],
      ['s-short', 'Shortlist for the new packs'],
      ['s-looks', 'Other first looks'],
      ['s-old', names(oldSets)],
      ['s-all', 'Everything else'],
    ];

    let html =
      '<section class="section section--intro"><h2 tabindex="-1">How to use this page</h2><ol class="steps">' +
      '<li><strong>Look.</strong> Open a pack in the bar above, or search for a code or a word such as “halo”. Select any picture to see it large, with its notes.</li>' +
      '<li><strong>Star.</strong> Star the pictures you want to keep. The star is on every picture and in the large view.</li>' +
      '<li><strong>Send.</strong> Open My picks, copy the codes and paste them into the chat.</li>' +
      '</ol><nav class="chips chips--wrap" aria-label="On this page">' +
      jumps.map((j) => '<button type="button" class="chip" data-jump="' + j[0] + '">' + esc(j[1]) + '</button>').join('') +
      '</nav></section>';

    // Three new packs: one row each.
    html +=
      '<section class="section" id="s-new"><h2 tabindex="-1">Three new packs</h2>' +
      '<p>Made overnight on December 3. You asked for ten first looks and said to pick three if no reply came within ten minutes. None came, so at 12:12 AM Computer picked ' +
      esc(names(newSets)) +
      '. Every pick and rating in this gallery is Computer’s, and nothing is approved. Any pack can be swapped for one of the ' +
      looksLeft +
      ' other first looks.</p>' +
      '<p>Each row shows where the pack started, then line-ups 6A, 6B and 6C (three different sixes; 6A is Computer’s first choice), then the four set reveals Computer rates highest.</p>';
    newSets.forEach((st) => {
      html +=
        '<div class="pack" data-scope><h3 class="sub">' +
        esc(st.name) +
        count(fmt(st.count)) +
        '</h3><p>' +
        esc((st.about || '').replace(/^New overnight\.\s*/, '')) +
        '</p>' +
        grids(sheetsOf((G.lead || {})[st.key])) +
        '<p class="more"><button type="button" class="btn" data-view="' +
        st.key +
        '">See all ' +
        fmt(st.count) +
        ' ' +
        esc(st.name) +
        ' pictures</button></p></div>';
    });
    html += '</section>';

    // Two projects: line-up 6A of every pack, side by side.
    html +=
      '<section class="section" id="s-projects"><h2 tabindex="-1">Two projects</h2>' +
      '<p>You said this becomes two projects of three packs each. Line-up 6A of each pack is shown side by side, so you can check that the three packs in a project look different from one another.</p>';
    (G.projects || []).forEach((pr) => {
      const sheets = sheetsOf(pr.sets.map((k) => (G.newest[k] || [])[0]));
      html += '<div data-scope><h3 class="sub">' + esc(pr.title) + '</h3><p>' + esc(pr.note) + '</p>' + grids(sheets) + '</div>';
    });
    html += '</section>';

    html +=
      '<section class="section" id="s-short"><h2 tabindex="-1">Shortlist for the new packs</h2><p>' +
      fmt(shortOf(newSets)) +
      ' pictures, picked by Computer as the strongest of the night. A suggestion, not a decision.</p>' +
      shortBlocks(newSets) +
      '</section>';

    html +=
      '<section class="section" id="s-looks"><h2 tabindex="-1">The ' +
      looksLeft +
      ' other first looks</h2><p>Not taken further. Any of them can replace one of the three packs: say which, and it gets the same treatment. Computer’s runner-ups were Nocturne for the girly project and Corsair for the other.</p>' +
      otherLooks('h3') +
      '</section>';

    // The three earlier packs, unchanged.
    const newestOld = [];
    oldSets.forEach((st) => (G.newest[st.key] || []).forEach((c) => newestOld.push(c)));
    html +=
      '<section class="section" id="s-old"><h2 tabindex="-1">' +
      esc(names(oldSets)) +
      '</h2><p>You said you already know what you want to do with these three and will send the exact pictures. None of their pictures were touched overnight; what follows is the same as before.</p>' +
      '<div data-scope><h3 class="sub">You liked SWFX41</h3><p>SWFX41 first, then the pictures closest to it: the same scythe with its effect off, the halo on other weapons, the halo over a whole set, and four effects on the newest scythe.</p>' +
      grids(sheetsOf(G.likedRelated)) +
      '</div><div data-scope><h3 class="sub">Newest line-ups</h3><p>Line-ups 6A and 6B for each set. 6A is line-up 5A with every weapon in an all-out version; 6B is an alternative built from other all-out versions. Six weapons per set is an assumption, and any weapon can be swapped.</p>' +
      grids(sheetsOf(newestOld)) +
      '</div><h3 class="sub">Shortlist' +
      count(fmt(shortOf(oldSets))) +
      '</h3><p>Picked by Computer as the strongest of the earlier rounds. A suggestion, not a decision.</p>' +
      shortBlocks(oldSets) +
      '</section>';

    html +=
      '<section class="section" id="s-all"><h2 tabindex="-1">Everything else</h2><p>All ' +
      fmt(G.total) +
      ' pictures are in the tabs above, and the choices that are still open are under Decisions. Rounds 1 to 4 are not in this gallery.</p><div class="chips chips--wrap">' +
      G.sets
        .map(
          (st) =>
            '<button type="button" class="chip" data-view="' +
            st.key +
            '">' +
            esc(st.name) +
            ' <span class="count">' +
            fmt(st.count) +
            '</span></button>'
        )
        .join('') +
      '<button type="button" class="chip" data-view="decisions">Decisions <span class="count">' +
      G.decisions.length +
      '</span></button></div></section>';
    return html;
  }

  function viewDecisions() {
    const D = G.decisions;
    const groups = (G.decisionGroups || []).filter((g) => D.some((d) => d.grp === g.id));
    const grouped = groups.length > 1;
    const groupTitle = {};
    groups.forEach((g) => {
      groupTitle[g.id] = g.title;
    });
    const num = new Map();
    D.forEach((d, i) => num.set(d.id, i + 1));
    const toc = (list) =>
      '<ol class="toc" role="list">' +
      list
        .map(
          (d) =>
            '<li><button type="button" data-jump="d-' +
            d.id +
            '"><span class="toc__n">' +
            num.get(d.id) +
            '</span><span>' +
            esc(d.title) +
            '</span></button></li>'
        )
        .join('') +
      '</ol>';
    let html =
      '<section class="section section--intro"><h2 tabindex="-1">Open decisions</h2><p>' +
      D.length +
      ' choices that are still open, each with the pictures that bear on it. Nothing here is decided until you say so.</p>';
    if (grouped) {
      groups.forEach((g) => {
        const list = D.filter((d) => d.grp === g.id);
        html += '<h3 class="sub">' + esc(g.title) + count(list.length) + '</h3><p>' + esc(g.note) + '</p>' + toc(list);
      });
    } else {
      html += toc(D);
    }
    html += '</section>';
    D.forEach((d, i) => {
      html +=
        '<section class="section" id="d-' +
        d.id +
        '" data-scope><p class="kicker">Decision ' +
        (i + 1) +
        ' of ' +
        D.length +
        (grouped && groupTitle[d.grp] ? ' · ' + esc(groupTitle[d.grp]) : '') +
        '</p><h3 class="dec-title" tabindex="-1">' +
        esc(d.title) +
        '</h3><p>' +
        esc(d.text) +
        '</p>';
      if (d.links && d.links.length) {
        html +=
          '<p class="links">' +
          d.links
            .map((l) => '<a href="' + esc(l.url) + '" target="_blank" rel="noopener noreferrer">' + esc(l.label) + '</a>')
            .join(' · ') +
          '</p>';
      }
      d.blocks.forEach((b) => {
        html +=
          '<h4 class="sub">' +
          esc(b.label) +
          ' <span class="count">' +
          b.codes.length +
          '</span></h4>' +
          grids(b.codes.map((c) => by.get(c)));
      });
      html += '</section>';
    });
    return html;
  }

  // Search: every word must appear in the code, name, caption, weapon list, set, kind or flaw note.
  const norm = (t) => String(t).toLowerCase().replace(/[-'’]/g, '');
  const hay = new Map();
  function hayOf(s) {
    let h = hay.get(s.c);
    if (!h) {
      h = norm(
        [
          s.c,
          s.n,
          s.cap || '',
          (s.wp || []).join(' '),
          setBy[s.s].name,
          groupBy[s.g].title,
          s.flaw ? 'known flaw ' + s.flaw : '',
          s.sl ? 'shortlist' : '',
          s.liked ? 'liked' : '',
          'round' + s.r,
        ].join(' ')
      );
      // An arbalest is a crossbow, so either word finds the same pictures.
      if (h.indexOf('arbalest') !== -1 && h.indexOf('crossbow') === -1) h += ' crossbow';
      hay.set(s.c, h);
    }
    return h;
  }

  let lastCount = '';
  function viewSearch(q) {
    const words = norm(q)
      .replace(/\bround\s+(\d+)\b/g, 'round$1')
      .split(/\s+/)
      .filter(Boolean);
    const hits = new Set();
    G.sheets.forEach((s) => {
      const h = hayOf(s);
      if (words.every((w) => h.indexOf(w) !== -1)) hits.add(s.c);
    });
    const shown = '“' + esc(q) + '”';
    if (!hits.size) {
      lastCount = 'Nothing matches ' + q;
      return (
        '<section class="section section--intro empty"><h2 tabindex="-1">Nothing matches ' +
        shown +
        '</h2><p>Try a code such as PT182, a weapon such as scythe, a pack such as Alchemist, or an effect such as halo.</p><p><button type="button" class="btn" data-clear>Clear search</button></p></section>'
      );
    }
    lastCount = plural(hits.size, 'picture matches', 'pictures match') + ' ' + q;
    const exact = by.get(q.toUpperCase().replace(/\s+/g, ''));
    let html =
      '<section class="section section--intro" data-scope><div class="view-head"><div><h2 tabindex="-1">' +
      plural(hits.size, 'picture matches', 'pictures match') +
      ' ' +
      shown +
      '</h2></div><button type="button" class="btn" data-clear>Clear search</button></div>';
    if (exact) html += '<h3 class="sub">This code</h3>' + grids([exact]);
    G.sets.forEach((st) => {
      const found = orderedCodes(st.key)
        .filter((c) => hits.has(c) && (!exact || c !== exact.c))
        .map((c) => by.get(c));
      if (!found.length) return;
      // Wide sheets first, then the two tall shapes, so each shape fills its own rows.
      const sheets = ['w', 'm', 't'].reduce((all, shape) => all.concat(found.filter((s) => s.a === shape)), []);
      html +=
        '<h3 class="sub">' +
        esc(st.name) +
        ' <span class="count">' +
        sheets.length +
        '</span></h3>' +
        grids(sheets, true);
    });
    return html + '</section>';
  }

  function render() {
    const q = state.q.trim();
    let html;
    if (q) html = viewSearch(q);
    else if (state.view === 'start') html = viewStart();
    else if (state.view === 'decisions') html = viewDecisions();
    else html = viewSet(state.view);
    main.innerHTML = html;
    syncTabs();
  }

  // ---------------------------------------------------------------- tabs, bar and scrolling
  function buildTabs() {
    const items = [
      ['start', 'Start here', '', false],
      ['decisions', 'Decisions', G.decisions.length + '<span class="sr-only"> open</span>', false],
    ].concat(G.sets.map((s) => [s.key, s.name, fmt(s.count) + '<span class="sr-only"> pictures</span>', !!s.isNew]));
    $('#tabs').innerHTML = items
      .map(
        (it) =>
          '<button type="button" class="tab" data-view="' +
          it[0] +
          '">' +
          esc(it[1]) +
          (it[3] ? '<span class="tab__new"><span class="sr-only">, </span>New</span>' : '') +
          (it[2] ? '<span class="tab__n"><span class="sr-only">, </span>' + it[2] + '</span>' : '') +
          '</button>'
      )
      .join('');
  }

  function syncTabs() {
    const searching = !!state.q.trim();
    $$('.tab').forEach((t) => {
      if (!searching && t.dataset.view === state.view) t.setAttribute('aria-current', 'page');
      else t.removeAttribute('aria-current');
    });
  }

  const topOfMain = () => Math.max(0, main.getBoundingClientRect().top + window.scrollY - bar.offsetHeight);

  function scrollToTop() {
    const y = topOfMain();
    if (window.scrollY > y) window.scrollTo({ top: y, behavior: 'instant' });
  }

  function setView(v) {
    if (!HASH[v]) return;
    state.view = v;
    state.q = '';
    qInput.value = '';
    live.textContent = '';
    render();
    scrollToTop();
    writeHash();
    const tab = $('.tab[aria-current]');
    if (tab) tab.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'instant' });
  }

  function setOrder(o) {
    if (o === state.order) return;
    state.order = o;
    render();
    const b = $('[data-order="' + o + '"]', main);
    if (b) b.focus({ preventScroll: true });
  }

  function jumpTo(id) {
    const el = document.getElementById(id);
    if (!el) return;
    const go = () => el.scrollIntoView({ block: 'start', behavior: 'instant' });
    go();
    raf(go);
    const head = $('h2, h3', el);
    if (head) head.focus({ preventScroll: true });
  }

  // Keeps the picture at the top of the screen in place while the grid changes size.
  function withAnchor(fn) {
    const floor = bar.getBoundingClientRect().bottom;
    let anchor = null;
    let top = 0;
    if (window.scrollY > topOfMain()) {
      const tiles = $$('.tile__open', main);
      for (let i = 0; i < tiles.length; i += 1) {
        const r = tiles[i].getBoundingClientRect();
        if (r.bottom > floor + 8) {
          anchor = tiles[i];
          top = r.top;
          break;
        }
      }
    }
    fn();
    if (anchor) window.scrollBy({ top: anchor.getBoundingClientRect().top - top, behavior: 'instant' });
  }

  function setSize(size) {
    withAnchor(() => {
      document.documentElement.dataset.tile = size;
    });
    $$('[data-size]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.size === size)));
  }

  // ---------------------------------------------------------------- search
  let searchTimer = 0;
  function applySearch() {
    const was = state.q.trim();
    const now = qInput.value.trim();
    state.q = qInput.value;
    if (was === now) return;
    render();
    scrollToTop();
    live.textContent = now ? lastCount : '';
  }

  function clearSearch(focusInput) {
    clearTimeout(searchTimer);
    qInput.value = '';
    state.q = '';
    live.textContent = '';
    render();
    scrollToTop();
    if (focusInput) qInput.focus({ preventScroll: true });
  }

  // ---------------------------------------------------------------- picks
  const pickList = () => Array.from(picks).sort((a, b) => pos.get(a) - pos.get(b));

  function picksText() {
    const list = pickList();
    const lines = ['Weapon Pack 2 picks'];
    G.sets.forEach((st) => {
      const codes = list.filter((c) => by.get(c).s === st.key);
      if (codes.length) lines.push(st.name + ': ' + codes.join(', '));
    });
    return lines.join('\n');
  }

  function syncPicks(code) {
    $$(code ? '[data-star="' + code + '"]' : '[data-star]', main).forEach((b) =>
      b.setAttribute('aria-pressed', String(picks.has(b.dataset.star)))
    );
    picksN.textContent = String(picks.size);
    picksBtn.classList.toggle('has-picks', picks.size > 0);
    if (lb.open) syncLightboxStar();
    if (picksDlg.open) renderPicks();
    writeHash();
  }

  function togglePick(code) {
    if (!by.has(code)) return;
    if (picks.has(code)) picks.delete(code);
    else picks.add(code);
    syncPicks(code);
  }

  let confirmClear = false;
  function renderPicks() {
    const body = $('#picks-body');
    const list = pickList();
    $('#picks-title').textContent = list.length ? 'My picks (' + list.length + ')' : 'My picks';
    if (!list.length) {
      body.innerHTML =
        '<p class="panel__empty">No picks yet. Star any picture and it is listed here, ready to copy into the chat.</p>';
      return;
    }
    let html = '';
    G.sets.forEach((st) => {
      const codes = list.filter((c) => by.get(c).s === st.key);
      if (!codes.length) return;
      html +=
        '<div><h3>' +
        esc(st.name) +
        ' <span class="count">' +
        codes.length +
        '</span></h3><ul class="picks-list" role="list">' +
        codes
          .map((c) => {
            const s = by.get(c);
            return (
              '<li class="pick"><button type="button" class="pick__open" data-open="' +
              c +
              '"><img src="t/' +
              c +
              '.webp" width="' +
              s.tw +
              '" height="' +
              s.th +
              '" loading="lazy" decoding="async" alt="' +
              esc(c + ', ' + s.n) +
              '"></button><div class="pick__row"><span class="pick__code">' +
              c +
              '</span><button type="button" class="icon-btn" data-unpick="' +
              c +
              '" aria-label="Remove ' +
              c +
              '">' +
              icon('x') +
              '</button></div></li>'
            );
          })
          .join('') +
        '</ul></div>';
    });
    html +=
      '<div><h3><label for="picks-text">Codes to paste into the chat</label></h3><textarea class="codes" id="picks-text" rows="4" readonly>' +
      esc(picksText()) +
      '</textarea><div class="panel__actions"><button type="button" class="btn btn--primary" id="picks-copy">' +
      icon('copy') +
      'Copy codes</button>' +
      (confirmClear
        ? '<button type="button" class="btn" id="picks-clear-yes">Yes, clear all ' +
          list.length +
          '</button><button type="button" class="btn" id="picks-clear-no">Keep them</button>'
        : '<button type="button" class="btn" id="picks-clear">Clear all</button>') +
      '</div><p class="panel__note">Picks are not saved anywhere. Copy the codes before you close this page.</p></div>';
    body.innerHTML = html;
  }

  // ---------------------------------------------------------------- dialogs, toast, copy
  const openStack = [];
  const topDialog = () => openStack[openStack.length - 1] || null;

  function showDialog(d) {
    if (d.open) return;
    d.showModal();
    // The Close button takes the focus. This is done here and not with an autofocus attribute, because
    // inside a frame on another site the browser logs an error for every autofocus attribute it meets
    // while the page loads.
    const first = d.querySelector('[data-first-focus]');
    if (first) first.focus({ preventScroll: true });
    openStack.push(d);
    document.documentElement.classList.add('is-modal');
  }

  function dialogClosed(d) {
    const i = openStack.indexOf(d);
    if (i !== -1) openStack.splice(i, 1);
    if (!openStack.length) document.documentElement.classList.remove('is-modal');
    if (toastEl.parentNode === d) document.body.appendChild(toastEl);
  }

  let toastTimer = 0;
  function toast(msg) {
    // A modal dialog sits above the page, so the message has to live inside it to be seen.
    const host = topDialog() || document.body;
    if (toastEl.parentNode !== host) host.appendChild(toastEl);
    toastEl.textContent = msg;
    raf(() => toastEl.classList.add('is-on'));
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('is-on'), 2600);
  }

  function copyText(text, okMsg, field, btn) {
    const failed = () => {
      if (field) {
        field.focus();
        field.select();
      }
      toast('Copy did not work here. The text is selected, so copy it by hand.');
    };
    // The older copy command is tried first. It needs no permission, so it also works when the page is
    // shown inside a frame on another site, where the newer clipboard interface is refused, and it runs
    // straight inside the click or tap, which some browsers insist on.
    const legacy = () => {
      let ok = false;
      let ta = null;
      try {
        ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.setAttribute('aria-hidden', 'true');
        ta.style.cssText = 'position:fixed;left:0;top:0;width:1px;height:1px;opacity:0;font-size:16px';
        (topDialog() || document.body).appendChild(ta);
        ta.select();
        ta.setSelectionRange(0, text.length);
        ok = document.execCommand('copy');
      } catch (err) {
        ok = false;
      }
      if (ta) ta.remove();
      if (btn) btn.focus({ preventScroll: true });
      return ok;
    };
    if (legacy()) {
      toast(okMsg);
    } else if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(() => toast(okMsg), failed);
    } else {
      failed();
    }
  }

  // ---------------------------------------------------------------- large view
  const LB = { list: [], i: 0, scope: null, stack: [], zoom: false, pre: [], want: '' };
  const cur = () => by.get(LB.list[LB.i]);

  // The picture element keeps showing the previous file until the next one arrives, so remember which file is wanted.
  function setSrc(url, from) {
    img.dataset.from = from;
    img.src = url;
    LB.want = img.src;
  }

  function linkCodes(text, self) {
    return esc(text).replace(/\b[A-Z]{2}(?:FX)?\d+\b/g, (c) =>
      c !== self && by.has(c) ? '<button type="button" class="codelink" data-goto="' + c + '">' + c + '</button>' : c
    );
  }

  function listLabel(s) {
    const dir = s.rows ? 'top to bottom' : 'left to right';
    if (s.k === 'turn') return 'Views, ' + dir;
    if (s.k === 'versions') return 'Versions, ' + dir;
    if (s.k === 'guns') return 'Guns, ' + dir;
    return 'Weapons, ' + dir;
  }

  function bodyHTML(s) {
    let h = '';
    if (s.liked) h += '<div class="note note--liked">' + icon('star') + '<p>' + esc(s.liked) + '</p></div>';
    if (s.cap) h += '<p class="lb__cap">' + linkCodes(s.cap, s.c) + '</p>';
    if (s.wp && s.wp.length) {
      h +=
        '<div><h3>' +
        listLabel(s) +
        '</h3><ol class="lb__list">' +
        s.wp.map((w) => '<li>' + esc(w) + '</li>').join('') +
        '</ol></div>';
    }
    if (s.flaw) h += '<div class="note"><h3>Known flaw</h3><p>' + linkCodes(s.flaw, s.c) + '</p></div>';
    if (s.sl) {
      h +=
        '<p class="fine">On the shortlist, picked by Computer as one of the strongest of the night. A suggestion, not a decision.</p>';
    }
    return h;
  }

  function syncLightboxStar() {
    const s = cur();
    if (!s) return;
    const on = picks.has(s.c);
    $('#lb-star').classList.toggle('is-on', on);
    $('#lb-star-label').textContent = on ? 'Remove from my picks' : 'Add to my picks';
  }

  function syncZoomBtn() {
    zoomBtn.innerHTML = icon(LB.zoom ? 'zoomOut' : 'zoom');
    zoomBtn.setAttribute('aria-label', LB.zoom ? 'Zoom out' : 'Zoom in');
  }

  function preload(i) {
    if (i < 0 || i >= LB.list.length) return null;
    const p = new Image();
    p.src = 'f/' + LB.list[i] + '.webp';
    return p;
  }

  function showLightbox() {
    const s = cur();
    const n = LB.list.length;
    zoomOff();
    img.classList.remove('is-ready');
    $('#lb-err').hidden = true;
    scroller.style.backgroundImage = 'url("t/' + s.c + '.webp")';
    img.alt = s.c + ', ' + s.n;
    setSrc('f/' + s.c + '.webp', 'local');
    if (img.complete && img.naturalWidth && img.currentSrc === LB.want) img.classList.add('is-ready');

    $('#lb-pos').textContent = fmt(LB.i + 1) + ' of ' + fmt(n);
    $('#lb-title').innerHTML = '<span class="code">' + s.c + '</span>' + esc(s.n);
    $('#lb-meta').textContent = setBy[s.s].name + ' · ' + groupBy[s.g].title + ' · Round ' + s.r;
    $('#lb-body').innerHTML = bodyHTML(s);
    const url = G.rawBase + s.u;
    $('#lb-full').href = url;
    $('#lb-url').value = url;
    $('#lb-prev').setAttribute('aria-disabled', String(LB.i <= 0));
    $('#lb-next').setAttribute('aria-disabled', String(LB.i >= n - 1));
    const back = $('#lb-back');
    const last = LB.stack[LB.stack.length - 1];
    back.hidden = !last;
    if (last) back.innerHTML = icon('back') + 'Back to ' + last.list[last.i];
    syncLightboxStar();
    info.scrollTop = 0;
    LB.pre = [preload(LB.i + 1), preload(LB.i - 1)];
    writeHash();
  }

  function openLightbox(list, i, scope) {
    if (!list.length || i < 0 || i >= list.length) return;
    LB.list = list;
    LB.i = i;
    LB.scope = scope || null;
    LB.stack = [];
    showDialog(lb);
    showLightbox();
  }

  function openFromTile(btn) {
    const scope = btn.closest('[data-scope]') || main;
    const tiles = $$('.tile__open', scope);
    openLightbox(
      tiles.map((t) => t.dataset.code),
      tiles.indexOf(btn),
      scope
    );
  }

  function step(d) {
    const j = LB.i + d;
    if (j < 0 || j >= LB.list.length) return;
    LB.i = j;
    showLightbox();
  }

  // A code inside a caption opens that picture; "Back to" returns to where the jump was made.
  function goTo(code) {
    const s = by.get(code);
    if (!s) return;
    LB.stack.push({ list: LB.list, i: LB.i });
    LB.list = orderedCodes(s.s);
    LB.i = LB.list.indexOf(code);
    showLightbox();
    $('#lb-back').focus({ preventScroll: true });
  }

  function goBack() {
    const p = LB.stack.pop();
    if (!p) return;
    LB.list = p.list;
    LB.i = p.i;
    showLightbox();
    const back = $('#lb-back');
    (back.hidden ? $('#lb-close') : back).focus({ preventScroll: true });
  }

  // Where the picture sits inside the stage while it is fitted to the screen.
  function fitRect() {
    const cs = window.getComputedStyle(scroller);
    const px = parseFloat(cs.paddingLeft) || 0;
    const py = parseFloat(cs.paddingTop) || 0;
    const cw = scroller.clientWidth - px * 2;
    const ch = scroller.clientHeight - py * 2;
    const s = cur();
    const ar = img.naturalWidth && img.naturalHeight ? img.naturalWidth / img.naturalHeight : s.tw / s.th;
    let w = cw;
    let h = cw / ar;
    if (h > ch) {
      h = ch;
      w = ch * ar;
    }
    return { x: px + (cw - w) / 2, y: py + (ch - h) / 2, w: w, h: h, ar: ar };
  }

  function loadFull(s, again) {
    if (img.dataset.from !== 'local') return;
    const hi = new Image();
    const swap = () => {
      if (!lb.open || cur() !== s || img.dataset.from !== 'local' || !hi.naturalWidth) return;
      setSrc(hi.src, 'remote');
    };
    hi.onload = () => {
      if (hi.decode) hi.decode().then(swap, swap);
      else swap();
    };
    // A request for the original now and then comes back as an error (seen in testing).
    // Try once more a moment later; if that fails too, the zoomed picture stays the
    // 1920 px copy from this site.
    hi.onerror = () => {
      if (again) return;
      setTimeout(() => {
        if (lb.open && cur() === s && LB.zoom) loadFull(s, true);
      }, 1200);
    };
    hi.src = G.rawBase + s.u;
  }

  function zoomOn(clientX, clientY) {
    if (LB.zoom || !img.classList.contains('is-ready')) return;
    const s = cur();
    const f = fitRect();
    const box = scroller.getBoundingClientRect();
    const px = clientX == null ? box.width / 2 : clientX - box.left;
    const py = clientY == null ? box.height / 2 : clientY - box.top;
    const fx = Math.min(1, Math.max(0, (px - f.x) / f.w));
    const fy = Math.min(1, Math.max(0, (py - f.y) / f.h));
    const full = FULL[s.a] || FULL.w;
    const dpr = window.devicePixelRatio || 1;
    let w = Math.min(full[0], Math.max(full[0] / dpr, f.w * 2));
    if (w < f.w * 1.5) w = f.w * 1.5;
    w = Math.round(w);
    const h = Math.round(w / f.ar);
    LB.zoom = true;
    stage.classList.add('is-zoom');
    img.style.width = w + 'px';
    img.style.height = h + 'px';
    scroller.style.backgroundImage = 'none';
    const offX = Math.max(0, (scroller.clientWidth - w) / 2);
    const offY = Math.max(0, (scroller.clientHeight - h) / 2);
    scroller.scrollLeft = fx * w + offX - px;
    scroller.scrollTop = fy * h + offY - py;
    syncZoomBtn();
    loadFull(s);
  }

  function zoomOff() {
    if (!LB.zoom) return;
    LB.zoom = false;
    stage.classList.remove('is-zoom', 'is-drag');
    img.style.width = '';
    img.style.height = '';
    scroller.scrollLeft = 0;
    scroller.scrollTop = 0;
    syncZoomBtn();
  }

  img.addEventListener('load', () => {
    if (!img.currentSrc || img.currentSrc === LB.want) img.classList.add('is-ready');
  });
  img.addEventListener('error', () => {
    const s = cur();
    if (!lb.open || !s) return;
    // The copy on this site is tried first, then the same picture on GitHub.
    if (img.dataset.from === 'local') setSrc(G.rawBase + s.u, 'remote');
    else $('#lb-err').hidden = false;
  });
  img.addEventListener('dragstart', (e) => e.preventDefault());

  // Mouse: drag to move around a zoomed picture. Touch: swipe sideways for the next or previous picture.
  let ptr = null;
  let swallowClick = false;
  scroller.addEventListener('pointerdown', (e) => {
    swallowClick = false;
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    ptr = {
      id: e.pointerId,
      x: e.clientX,
      y: e.clientY,
      sl: scroller.scrollLeft,
      st: scroller.scrollTop,
      mouse: e.pointerType === 'mouse',
      drag: false,
    };
  });
  scroller.addEventListener('pointermove', (e) => {
    if (!ptr || e.pointerId !== ptr.id || !ptr.mouse || !LB.zoom) return;
    const dx = e.clientX - ptr.x;
    const dy = e.clientY - ptr.y;
    if (!ptr.drag && Math.hypot(dx, dy) > 5) {
      ptr.drag = true;
      stage.classList.add('is-drag');
      try {
        scroller.setPointerCapture(ptr.id);
      } catch (err) {
        /* capture is a nicety */
      }
    }
    if (ptr.drag) {
      scroller.scrollLeft = ptr.sl - dx;
      scroller.scrollTop = ptr.st - dy;
    }
  });
  const pointerEnd = (e) => {
    if (!ptr || e.pointerId !== ptr.id) return;
    const dx = e.clientX - ptr.x;
    const dy = e.clientY - ptr.y;
    if (ptr.drag) {
      swallowClick = true;
      stage.classList.remove('is-drag');
    } else if (
      !ptr.mouse &&
      !LB.zoom &&
      e.type === 'pointerup' &&
      Math.abs(dx) > 48 &&
      Math.abs(dx) > Math.abs(dy) * 1.5
    ) {
      swallowClick = true;
      step(dx < 0 ? 1 : -1);
    }
    ptr = null;
  };
  scroller.addEventListener('pointerup', pointerEnd);
  scroller.addEventListener('pointercancel', pointerEnd);
  scroller.addEventListener('click', (e) => {
    if (swallowClick) {
      swallowClick = false;
      return;
    }
    if (LB.zoom) {
      zoomOff();
      return;
    }
    const f = fitRect();
    const box = scroller.getBoundingClientRect();
    const x = e.clientX - box.left;
    const y = e.clientY - box.top;
    if (x < f.x || x > f.x + f.w || y < f.y || y > f.y + f.h) return;
    zoomOn(e.clientX, e.clientY);
  });

  zoomBtn.addEventListener('click', () => {
    if (LB.zoom) zoomOff();
    else zoomOn();
  });
  $('#lb-prev').addEventListener('click', () => step(-1));
  $('#lb-next').addEventListener('click', () => step(1));
  $('#lb-close').addEventListener('click', () => lb.close());
  $('#lb-back').addEventListener('click', goBack);
  $('#lb-star').addEventListener('click', () => togglePick(cur().c));
  $('#lb-copy').addEventListener('click', (e) =>
    copyText($('#lb-url').value, 'Link copied', $('#lb-url'), e.currentTarget)
  );
  $('#lb-url').addEventListener('focus', (e) => e.currentTarget.select());
  $('#lb-body').addEventListener('click', (e) => {
    const b = e.target.closest('[data-goto]');
    if (b) goTo(b.dataset.goto);
  });

  lb.addEventListener('close', () => {
    const s = cur();
    const scope = LB.scope;
    zoomOff();
    LB.stack = [];
    LB.pre = [];
    dialogClosed(lb);
    writeHash();
    if (!s) return;
    if (picksDlg.open) {
      const p = $('[data-open="' + s.c + '"]', picksDlg) || $('#picks-close');
      p.focus({ preventScroll: true });
      return;
    }
    // Leave the page on the picture that was open last, not the one that was opened first.
    if (scope && document.contains(scope)) {
      const t = $('.tile__open[data-code="' + s.c + '"]', scope);
      if (t) {
        const r = t.getBoundingClientRect();
        if (r.top < bar.getBoundingClientRect().bottom + 8 || r.bottom > window.innerHeight - 8) {
          t.scrollIntoView({ block: 'center', behavior: 'instant' });
        }
        t.focus({ preventScroll: true });
      }
    }
  });

  // ---------------------------------------------------------------- picks panel events
  picksBtn.addEventListener('click', () => {
    confirmClear = false;
    renderPicks();
    showDialog(picksDlg);
  });
  $('#picks-close').addEventListener('click', () => picksDlg.close());
  picksDlg.addEventListener('close', () => dialogClosed(picksDlg));
  picksDlg.addEventListener('click', (e) => {
    if (e.target === picksDlg) {
      picksDlg.close();
      return;
    }
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.open) {
      const list = pickList();
      openLightbox(list, list.indexOf(b.dataset.open), null);
    } else if (b.dataset.unpick) {
      const all = $$('[data-unpick]', picksDlg);
      const at = all.indexOf(b);
      confirmClear = false;
      togglePick(b.dataset.unpick);
      const left = $$('[data-unpick]', picksDlg);
      (left[Math.min(at, left.length - 1)] || $('#picks-close')).focus({ preventScroll: true });
    } else if (b.id === 'picks-copy') {
      copyText(picksText(), 'Codes copied. Paste them into the chat.', $('#picks-text'), b);
    } else if (b.id === 'picks-clear') {
      confirmClear = true;
      renderPicks();
      $('#picks-clear-no').focus({ preventScroll: true });
    } else if (b.id === 'picks-clear-no') {
      confirmClear = false;
      renderPicks();
      $('#picks-clear').focus({ preventScroll: true });
    } else if (b.id === 'picks-clear-yes') {
      confirmClear = false;
      picks.clear();
      syncPicks();
      $('#picks-close').focus({ preventScroll: true });
      toast('Picks cleared');
    }
  });

  // ---------------------------------------------------------------- page events
  main.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b || !main.contains(b)) return;
    if (b.dataset.star) togglePick(b.dataset.star);
    else if (b.classList.contains('tile__open')) openFromTile(b);
    else if (b.dataset.jump) jumpTo(b.dataset.jump);
    else if (b.dataset.order) setOrder(b.dataset.order);
    else if (b.dataset.view) setView(b.dataset.view);
    else if (b.hasAttribute('data-clear')) clearSearch(true);
  });

  $('#tabs').addEventListener('click', (e) => {
    const b = e.target.closest('[data-view]');
    if (b) setView(b.dataset.view);
  });

  $$('[data-size]').forEach((b) => b.addEventListener('click', () => setSize(b.dataset.size)));

  qInput.addEventListener('input', () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(applySearch, 140);
  });
  qInput.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && qInput.value) {
      e.preventDefault();
      clearSearch(false);
    } else if (e.key === 'Enter') {
      clearTimeout(searchTimer);
      applySearch();
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey) return;
    const tag = e.target && e.target.tagName;
    const typing = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT';
    const top = topDialog();
    if (top === lb) {
      if (typing) return;
      if (e.key === 'ArrowLeft') step(-1);
      else if (e.key === 'ArrowRight') step(1);
      else if (e.key === 's' || e.key === 'S') togglePick(cur().c);
      else if (e.key === 'z' || e.key === 'Z') {
        if (LB.zoom) zoomOff();
        else zoomOn();
      } else return;
      e.preventDefault();
      return;
    }
    if (!top && !typing && e.key === '/') {
      e.preventDefault();
      qInput.focus();
    }
  });

  let scrollTick = false;
  window.addEventListener(
    'scroll',
    () => {
      if (scrollTick) return;
      scrollTick = true;
      raf(() => {
        scrollTick = false;
        totop.hidden = window.scrollY < topOfMain() + 700;
      });
    },
    { passive: true }
  );
  totop.addEventListener('click', () => {
    window.scrollTo({ top: topOfMain(), behavior: 'instant' });
    const h = $('h2', main);
    if (h) h.focus({ preventScroll: true });
  });

  const setBarHeight = () => document.documentElement.style.setProperty('--bar-h', bar.offsetHeight + 'px');
  if ('ResizeObserver' in window) new ResizeObserver(setBarHeight).observe(bar);
  window.addEventListener('resize', setBarHeight);

  const wide = window.matchMedia('(min-width: 900px)');
  const setPlaceholder = () => {
    qInput.placeholder = wide.matches ? 'Search by code, weapon or effect' : 'Search';
  };
  if (wide.addEventListener) wide.addEventListener('change', setPlaceholder);

  // ---------------------------------------------------------------- address (view, open picture and picks)
  function writeHash() {
    const s = lb.open ? cur() : null;
    let h = '#' + (s ? s.c : HASH[state.view]);
    if (picks.size) h += '?p=' + pickList().join('.');
    try {
      if (window.location.hash !== h) window.history.replaceState(null, '', h);
    } catch (err) {
      /* some embedded views do not allow it; the page works without */
    }
  }

  function readHash() {
    const out = { view: null, code: null, picks: [] };
    let raw = '';
    try {
      raw = decodeURIComponent(window.location.hash.replace(/^#/, ''));
    } catch (err) {
      raw = '';
    }
    const parts = raw.split('?');
    const left = parts[0] || '';
    if (FROM_HASH[left.toLowerCase()]) out.view = FROM_HASH[left.toLowerCase()];
    else if (by.has(left.toUpperCase())) out.code = left.toUpperCase();
    const m = /(?:^|&)p=([^&]*)/.exec(parts[1] || '');
    if (m) out.picks = m[1].split('.').filter((c) => by.has(c));
    return out;
  }

  function openCode(code) {
    const s = by.get(code);
    if (state.view !== s.s || state.q) {
      state.view = s.s;
      state.q = '';
      qInput.value = '';
      render();
    }
    const list = orderedCodes(s.s);
    openLightbox(list, list.indexOf(code), main);
  }

  window.addEventListener('hashchange', () => {
    const r = readHash();
    if (r.code) {
      if (!lb.open || cur().c !== r.code) {
        if (picksDlg.open) picksDlg.close();
        openCode(r.code);
      }
    } else if (r.view) {
      if (lb.open) lb.close();
      if (r.view !== state.view || state.q) setView(r.view);
    }
  });

  // ---------------------------------------------------------------- start
  $('#lede-total').textContent = fmt(G.total);
  buildTabs();
  setBarHeight();
  setPlaceholder();
  syncZoomBtn();
  document.documentElement.dataset.tile = 'm';

  const first = readHash();
  first.picks.forEach((c) => picks.add(c));
  if (first.code) state.view = by.get(first.code).s;
  else if (first.view) state.view = first.view;
  render();
  syncPicks();
  if (first.code) openCode(first.code);
})();
