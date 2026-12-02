// <cl-system-card code="OS-006" feed="…/feed.json"> — the shared system card (card-spec.md v1.0, KZ 02-12-26).
// Renders light-DOM markup with text nodes only; one feed fetch per page. Attribute `drafts` shows draft stories.
const STATUS = {
  'Live': ['●', 'live'],
  'In Build': ['◐', 'in-build'],
  'Concept': ['○', 'concept'],
};
const KIND = { operating_system: 'OS', framework: 'Framework', model: 'Model' };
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
    const item = feed && Array.isArray(feed.catalogue) ? feed.catalogue.find((i) => i.code === code) : null;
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

    card.append(cover, status, el('p', 'cl-card__kind', KIND[item.kind] || ''), name);
    const showDraft = this.hasAttribute('drafts');
    const story = item.story && (item.story_status === 'approved' || showDraft) ? item.story : item.what_it_does;
    if (story) card.append(el('p', 'cl-card__story', story));
    if (Number.isInteger(item.building_blocks)) {
      const n = item.building_blocks;
      card.append(el('p', 'cl-card__blocks', n + (n === 1 ? ' building block' : ' building blocks')));
    }
    this.replaceChildren(card);
  }
}

if (!customElements.get('cl-system-card')) customElements.define('cl-system-card', ClSystemCard);
