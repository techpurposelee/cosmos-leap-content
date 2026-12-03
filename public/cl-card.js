// <cl-system-card code="OS-006" feed="…/feed.json"> — the shared system card (card-spec.md v1.1, KZ 02-12-26).
// Renders light-DOM markup with text nodes only; one feed fetch per page. Attribute `drafts` shows draft stories.
const STATUS = {
  'Live': ['●', 'live'],
  'In Build': ['◐', 'in-build'],
  'Concept': ['○', 'concept'],
};
const KIND = { operating_system: 'OS', framework: 'Framework', model: 'Model' };
// 20x20 stroke pictograms (same as tools/build_covers_v2.py): OS = layers it runs on, Framework = a frame, Model = linked parts.
const ICON = {
  operating_system: '<path d="M10 2.5 17.5 6 10 9.5 2.5 6Z"/><path d="m2.5 10 7.5 3.5 7.5-3.5"/><path d="m2.5 14 7.5 3.5 7.5-3.5"/>',
  framework: '<rect x="2.5" y="2.5" width="15" height="15" rx="1.5"/><path d="M2.5 10h15M10 2.5v15"/>',
  model: '<circle cx="10" cy="4.5" r="2.2"/><circle cx="4.5" cy="15" r="2.2"/><circle cx="15.5" cy="15" r="2.2"/><path d="m8.9 6.5-3.3 6.5M11.1 6.5l3.3 6.5M6.7 15h6.6"/>',
  bricks: '<rect x="2" y="4" width="16" height="12" rx="1"/><path d="M2 10h16M10 4v6M6 10v6M14 10v6"/>',
};
const SVGNS = 'http://www.w3.org/2000/svg';

// Fixed, trusted markup from ICON only (never feed text).
function icon(key) {
  const svg = document.createElementNS(SVGNS, 'svg');
  svg.setAttribute('viewBox', '0 0 20 20');
  svg.setAttribute('class', 'cl-card__icon');
  svg.setAttribute('aria-hidden', 'true');
  svg.innerHTML = ICON[key] || '';
  return svg;
}
const feeds = new Map();

function load(url) {
  if (!feeds.has(url)) {
    feeds.set(url, fetch(url, { credentials: 'omit' }).then((r) => (r.ok ? r.json() : null)).catch(() => null));
  }
  return feeds.get(url);
}

function el(tag, cls, text) {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (text != null) n.textContent = text;
  return n;
}

function safeUrl(u, base) {
  try {
    const url = new URL(u, base);
    return url.protocol === 'https:' || url.protocol === 'http:' ? url.href : '';
  } catch {
    return '';
  }
}

class ClSystemCard extends HTMLElement {
  async connectedCallback() {
    const code = this.getAttribute('code');
    const feedUrl = this.getAttribute('feed') || 'feed.json';
    const base = new URL(feedUrl, document.baseURI);
    const feed = await load(base.href);
    const item = feed && Array.isArray(feed.catalogue) ? feed.catalogue.find((i) => (i.code || i.slug) === code) : null;
    if (!item || !STATUS[item.status]) return;
    const [mark, slug] = STATUS[item.status];
    const card = el('article', 'cl-card');
    card.dataset.code = item.code;
    card.dataset.status = slug;
    if (/^#[0-9a-f]{6}$/i.test(item.accent || '')) card.style.setProperty('--cl-item-accent', item.accent);

    const cover = el('div', 'cl-card__cover');
    const img = el('img');
    img.src = safeUrl(item.cover, base);
    img.alt = '';
    img.width = 640;
    img.height = 360;
    img.loading = 'lazy';
    img.decoding = 'async';
    cover.append(img);

    const status = el('p', 'cl-card__status');
    const m = el('span', 'cl-card__mark', mark);
    m.setAttribute('aria-hidden', 'true');
    status.append(m, document.createTextNode(' ' + item.status));

    const level = Math.min(6, Math.max(2, parseInt(this.getAttribute('level') || '3', 10)));
    const name = el('h' + level, 'cl-card__name');
    const a = el('a', null, item.name);
    a.href = safeUrl(item.url, base);
    name.append(a);

    card.append(cover, status, name);
    const showDraft = this.hasAttribute('drafts');
    const ok = item.story_status === 'approved' || showDraft;
    const impacts = ok && Array.isArray(item.impacts) ? item.impacts.filter((b) => typeof b === 'string' && b) : [];
    if (impacts.length) {
      const ul = el('ul', 'cl-card__impacts');
      impacts.forEach((b) => ul.append(el('li', null, b)));
      card.append(ul);
    } else {
      const story = item.story && ok ? item.story : item.what_it_does;
      if (story) card.append(el('p', 'cl-card__story', story));
    }
    const foot = el('div', 'cl-card__foot');
    if (Number.isInteger(item.building_blocks)) {
      const n = item.building_blocks;
      const b = el('p', 'cl-card__blocks');
      const txt = el('span', null);
      txt.append(el('strong', null, n + (n === 1 ? ' building block' : ' building blocks')), el('small', null, 'the parts it is built from'));
      b.append(icon('bricks'), txt);
      foot.append(b);
    }
    if (KIND[item.kind]) {
      const k = el('p', 'cl-card__kind');
      k.append(icon(item.kind), document.createTextNode(KIND[item.kind]));
      foot.append(k);
    }
    card.append(foot);
    this.replaceChildren(card);
  }
}

if (!customElements.get('cl-system-card')) customElements.define('cl-system-card', ClSystemCard);
