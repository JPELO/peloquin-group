// Peloquin Group site — data-driven rendering
// Everything here reads from /data/*.json so the page updates when those
// files change (either by hand, or via the GitHub Action described in README.md).

const BASE = document.body.dataset.base || '.';

async function loadJSON(path) {
  try {
    const res = await fetch(path, { cache: 'no-store' });
    if (!res.ok) throw new Error(res.status);
    return await res.json();
  } catch (err) {
    console.warn('Could not load', path, err);
    return null;
  }
}

function initials(name) {
  return name.split(' ').filter(Boolean).map(w => w[0]).slice(0, 2).join('').toUpperCase();
}

// Swap a placeholder box for a real <img> if the image actually loads.
// This lets us ship the site with no images at all and have real photos/figures
// "just work" the moment someone drops a file in the right place.
function trySwapImage(el, src, altText) {
  if (!src) return;
  const img = new Image();
  img.onload = () => {
    el.innerHTML = '';
    const tag = document.createElement('img');
    tag.src = src;
    tag.alt = altText || '';
    el.appendChild(tag);
  };
  img.onerror = () => { /* leave placeholder as-is */ };
  img.src = src;
}

/* ---------- Hero image ---------- */
function initHero() {
  const slot = document.getElementById('hero-image-slot');
  if (slot) trySwapImage(slot, `${BASE}/assets/img/hero.jpg`, 'Peloquin Group lab');
}

/* ---------- Project figures ---------- */
function initProjectFigures() {
  document.querySelectorAll('.project-figure[data-slug]').forEach(el => {
    const slug = el.dataset.slug;
    trySwapImage(el, `${BASE}/assets/img/projects/${slug}.jpg`, slug);
  });
}

/* ---------- PI avatar ---------- */
function initPiAvatar() {
  const el = document.getElementById('pi-avatar');
  if (el) trySwapImage(el, `${BASE}/assets/img/jake.jpg`, 'Dr. Jake Peloquin');
}

/* ---------- Publications ---------- */
function renderPublications(data) {
  const container = document.getElementById('pub-list');
  if (!container) return;
  if (!data || !data.publications || !data.publications.length) {
    container.innerHTML = '<p class="empty-state">No publications listed yet.</p>';
    return;
  }
  const sorted = [...data.publications].sort((a, b) => (b.year || 0) - (a.year || 0));
  container.innerHTML = sorted.map(pub => {
    const authors = (pub.authors || '').replace(/Peloquin, J\.?/g, '<strong>Peloquin, J.</strong>');
    const links = [];
    if (pub.doi) links.push(`<a class="pub-link" href="${pub.doi}" target="_blank" rel="noopener">DOI</a>`);
    if (pub.pdf) links.push(`<a class="pub-link" href="${pub.pdf}" target="_blank" rel="noopener">PDF</a>`);
    return `
      <div class="pub-item">
        <div class="pub-year">${pub.year || ''}</div>
        <div>
          <div class="pub-title">${pub.title}</div>
          <div class="pub-authors">${authors}</div>
          <div class="pub-journal">${pub.journal || ''}</div>
          ${links.length ? `<div class="pub-links">${links.join('')}</div>` : ''}
        </div>
      </div>`;
  }).join('');
}

/* ---------- News ---------- */
function renderNews(data) {
  const container = document.getElementById('news-list');
  if (!container) return;
  if (!data || !data.news || !data.news.length) {
    container.innerHTML = '<p class="empty-state">No news yet.</p>';
    return;
  }
  const sorted = [...data.news].sort((a, b) => new Date(b.date) - new Date(a.date));
  container.innerHTML = sorted.map(item => {
    const dateStr = item.date ? new Date(item.date + 'T00:00:00').toLocaleDateString('en-US', { month: 'long', year: 'numeric' }) : '';
    const titleHtml = item.link ? `<a href="${item.link}" target="_blank" rel="noopener">${item.title}</a>` : item.title;
    return `
      <div class="news-item">
        <div class="news-meta">
          <div class="news-date">${dateStr}</div>
          <div class="news-type">${item.type || 'Update'}</div>
        </div>
        <div>
          <h3>${titleHtml}</h3>
          <p>${item.body || ''}</p>
        </div>
      </div>`;
  }).join('');
}

/* ---------- Team ---------- */
function studentCardHTML(s) {
  const avatarInner = s.photo ? '' : initials(s.name);
  return `
    <a class="student-card" href="students/index.html?id=${encodeURIComponent(s.id)}">
      <div class="student-card-top">
        <div class="student-avatar" data-photo="${s.photo || ''}">${avatarInner}</div>
        <div>
          <div class="student-card-name">${s.name}</div>
          <div class="student-card-role">${s.role || ''}</div>
        </div>
      </div>
      <div class="student-card-project">${s.project || ''}</div>
    </a>`;
}

function renderTeam(data) {
  if (!data) return;
  const groups = { 'team-phd': data.phd || [], 'team-ms': data.ms || [], 'team-undergrad': data.undergrad || [] };
  Object.entries(groups).forEach(([elId, list]) => {
    const el = document.getElementById(elId);
    if (!el) return;
    if (!list.length) {
      el.innerHTML = '<p class="empty-state">None currently.</p>';
      return;
    }
    el.innerHTML = list.map(studentCardHTML).join('');
    // Swap in real photos where provided
    el.querySelectorAll('.student-avatar[data-photo]').forEach(avatarEl => {
      const photo = avatarEl.dataset.photo;
      if (photo) trySwapImage(avatarEl, `${BASE}/assets/img/students/${photo}`, '');
    });
  });
}

/* ---------- Boot ---------- */
(async function init() {
  initHero();
  initProjectFigures();
  initPiAvatar();

  const [pubs, news, team] = await Promise.all([
    loadJSON(`${BASE}/data/publications.json`),
    loadJSON(`${BASE}/data/news.json`),
    loadJSON(`${BASE}/data/students.json`),
  ]);

  renderPublications(pubs);
  renderNews(news);
  renderTeam(team);
})();
