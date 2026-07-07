*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
  --red: #CC0000;
  --red-light: #f7eaea;
  --text: #1c1c1c;
  --muted: #555;
  --light: #888;
  --border: #e0e0e0;
  --bg: #ffffff;
  --bg-alt: #f7f7f5;
  --bg-dark: #1c1c1c;
}

html { scroll-behavior: smooth; }

body {
  font-family: 'Inter', sans-serif;
  background: var(--bg);
  color: var(--text);
  font-size: 15px;
  line-height: 1.7;
}

img { max-width: 100%; display: block; }

/* NAV */
nav {
  position: sticky; top: 0; z-index: 100;
  background: rgba(255,255,255,0.92);
  backdrop-filter: blur(6px);
  border-bottom: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 2.5rem; height: 58px;
}
.nav-left { display: flex; align-items: center; gap: 1rem; }
.nav-wordmark {
  font-family: 'Source Serif 4', serif;
  font-size: 1.05rem; font-weight: 600; color: var(--red);
  text-decoration: none;
}
.nav-wordmark span { color: var(--text); }
.nav-divider { width: 1px; height: 18px; background: var(--border); }
.nav-sub { font-size: 0.72rem; color: var(--light); }
.nav-links { display: flex; gap: 2rem; list-style: none; }
.nav-links a {
  font-size: 0.8rem; color: var(--muted);
  text-decoration: none; transition: color 0.15s;
}
.nav-links a:hover { color: var(--text); }

/* HERO */
#home {
  border-bottom: 1px solid var(--border);
  position: relative;
  overflow: hidden;
  background:
    radial-gradient(circle at 88% 8%, rgba(204,0,0,0.06) 0%, rgba(204,0,0,0) 45%),
    var(--bg);
}
.hero-grid-pattern {
  position: absolute; inset: 0;
  background-image:
    linear-gradient(var(--border) 1px, transparent 1px),
    linear-gradient(90deg, var(--border) 1px, transparent 1px);
  background-size: 42px 42px;
  opacity: 0.35;
  mask-image: linear-gradient(to bottom, black, transparent 75%);
  pointer-events: none;
}
.hero-inner {
  position: relative;
  max-width: 1060px; margin: 0 auto;
  padding: 5rem 2.5rem 4.5rem;
  display: grid; grid-template-columns: 1fr 320px;
  gap: 5rem; align-items: center;
}
.hero-eyebrow {
  display: flex; align-items: center; gap: 0.6rem;
  font-size: 0.7rem; font-weight: 600; letter-spacing: 0.1em;
  text-transform: uppercase; color: var(--red); margin-bottom: 1.25rem;
}
.hero-eyebrow::before { content: ''; width: 18px; height: 2px; background: var(--red); }
h1 {
  font-family: 'Source Serif 4', serif;
  font-size: 2.75rem; font-weight: 600; line-height: 1.18;
  color: var(--text); margin-bottom: 1.25rem;
}
.hero-desc {
  font-size: 0.93rem; color: var(--muted); line-height: 1.85;
  margin-bottom: 2rem; max-width: 480px;
}
.hero-actions { display: flex; gap: 0.75rem; flex-wrap: wrap; }
.btn {
  display: inline-block; font-size: 0.78rem; font-weight: 500;
  text-decoration: none; padding: 0.6rem 1.35rem;
  border: 1px solid transparent; transition: all 0.15s;
  cursor: pointer;
}
.btn-primary { background: var(--red); color: #fff; border-color: var(--red); }
.btn-primary:hover { background: #aa0000; border-color: #aa0000; }
.btn-secondary { background: #fff; color: var(--text); border-color: var(--border); }
.btn-secondary:hover { border-color: #999; }

.hero-card {
  position: relative;
  background: var(--bg-alt); border: 1px solid var(--border);
  overflow: hidden;
}
.hero-card-image {
  width: 100%; aspect-ratio: 4/3;
  background: linear-gradient(135deg, #2a2a2a, #444);
  display: flex; align-items: center; justify-content: center;
  color: rgba(255,255,255,0.35); font-size: 0.72rem;
  text-align: center; padding: 1rem;
  border-bottom: 1px solid var(--border);
}
.hero-card-image img { width: 100%; height: 100%; object-fit: cover; }
.hero-card-body { padding: 1.5rem 1.75rem; }
.hero-card-label {
  font-size: 0.68rem; font-weight: 600; letter-spacing: 0.12em;
  text-transform: uppercase; color: var(--light); margin-bottom: 1rem;
}
.stat-row {
  display: flex; align-items: baseline; justify-content: space-between;
  border-top: 1px solid var(--border); padding: 0.7rem 0;
}
.stat-row-num {
  font-family: 'Source Serif 4', serif;
  font-size: 1.4rem; font-weight: 600; color: var(--text); line-height: 1;
}
.stat-row-label { font-size: 0.75rem; color: var(--light); }

/* SHARED */
.section-wrap { max-width: 1060px; margin: 0 auto; padding: 5rem 2.5rem; }
.section-header { margin-bottom: 2.75rem; }
.eyebrow {
  font-size: 0.68rem; font-weight: 600; letter-spacing: 0.14em;
  text-transform: uppercase; color: var(--red); margin-bottom: 0.5rem;
  display: flex; align-items: center; gap: 0.5rem;
}
.eyebrow::before { content: ''; width: 16px; height: 2px; background: var(--red); }
h2 {
  font-family: 'Source Serif 4', serif;
  font-size: 1.85rem; font-weight: 600; color: var(--text); line-height: 1.25;
}
.section-lead {
  margin-top: 0.6rem; font-size: 0.9rem; color: var(--muted);
  max-width: 580px; line-height: 1.8;
}

/* ABOUT */
#about { background: var(--bg-alt); border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); }
.about-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 5rem; margin-top: 2rem; }
.about-text p { font-size: 0.9rem; color: var(--muted); line-height: 1.85; margin-bottom: 1rem; }
.about-text p:last-child { margin-bottom: 0; }
.focus-list { display: flex; flex-direction: column; }
.focus-item {
  display: grid; grid-template-columns: 2.25rem 1fr;
  gap: 0.75rem; padding: 1rem 0;
  border-bottom: 1px solid var(--border); align-items: start;
}
.focus-item:first-child { border-top: 1px solid var(--border); }
.focus-num { font-size: 0.72rem; font-weight: 600; color: var(--red); padding-top: 0.1rem; }
.focus-item h3 { font-size: 0.87rem; font-weight: 600; margin-bottom: 0.2rem; }
.focus-item p { font-size: 0.82rem; color: var(--muted); line-height: 1.6; }

/* RESEARCH / PROJECTS */
#research { border-bottom: 1px solid var(--border); }
.projects-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 1.25rem; }
.project-card {
  border: 1px solid var(--border); background: #fff;
  transition: border-color 0.15s;
  overflow: hidden;
  display: flex; flex-direction: column;
}
.project-card:hover { border-color: #aaa; }
.project-figure {
  width: 100%; aspect-ratio: 16/10;
  background: var(--bg-alt);
  border-bottom: 1px solid var(--border);
  display: flex; align-items: center; justify-content: center;
  color: var(--light); font-size: 0.7rem; text-align: center; padding: 0.75rem;
}
.project-figure img { width: 100%; height: 100%; object-fit: cover; }
.project-card-body { padding: 1.6rem; flex: 1; display: flex; flex-direction: column; }
.proj-tag {
  display: inline-block; font-size: 0.63rem; font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase;
  color: var(--red); background: var(--red-light);
  padding: 0.18rem 0.55rem; margin-bottom: 0.9rem; width: fit-content;
}
.project-card h3 { font-size: 0.9rem; font-weight: 600; line-height: 1.4; margin-bottom: 0.6rem; }
.project-card p { font-size: 0.82rem; color: var(--muted); line-height: 1.7; }
.proj-foot {
  margin-top: 1.1rem; padding-top: 0.8rem;
  border-top: 1px solid var(--border);
  font-size: 0.7rem; color: var(--light);
}

/* TEAM */
#team { background: var(--bg-alt); border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); }
.pi-block {
  display: grid; grid-template-columns: 90px 1fr;
  gap: 2rem; align-items: start;
  border: 1px solid var(--border); border-left: 3px solid var(--red);
  padding: 2rem; background: #fff; margin-bottom: 3rem;
}
.avatar-pi {
  width: 82px; height: 82px;
  background: var(--bg-alt); border: 1px solid var(--border);
  display: flex; align-items: center; justify-content: center;
  font-family: 'Source Serif 4', serif;
  font-size: 1.5rem; font-weight: 600; color: var(--light);
  overflow: hidden;
}
.avatar-pi img { width: 100%; height: 100%; object-fit: cover; }
.pi-name {
  font-family: 'Source Serif 4', serif;
  font-size: 1.3rem; font-weight: 600; margin-bottom: 0.15rem;
}
.pi-title { font-size: 0.78rem; color: var(--red); font-weight: 500; margin-bottom: 0.7rem; }
.pi-bio { font-size: 0.87rem; color: var(--muted); line-height: 1.8; margin-bottom: 1rem; max-width: 680px; }
.pi-links { display: flex; gap: 1.25rem; flex-wrap: wrap; align-items: center; }
.pi-links a {
  display: inline-flex; align-items: center; gap: 0.4rem;
  font-size: 0.75rem; color: var(--muted); text-decoration: none;
  border-bottom: 1px solid transparent; transition: border-color 0.15s, color 0.15s;
}
.pi-links a:hover { border-color: var(--red); color: var(--red); }
.pi-links svg { width: 15px; height: 15px; flex-shrink: 0; }

.roster-section { margin-bottom: 2.25rem; }
.roster-label {
  font-size: 0.68rem; font-weight: 600; letter-spacing: 0.12em;
  text-transform: uppercase; color: var(--muted);
  border-bottom: 1px solid var(--border); padding-bottom: 0.5rem; margin-bottom: 1rem;
}
.student-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 1rem; }
.student-card {
  display: block; text-decoration: none; color: inherit;
  border: 1px solid var(--border); background: #fff;
  padding: 1.1rem; transition: border-color 0.15s;
}
.student-card:hover { border-color: #aaa; }
.student-card-top { display: flex; gap: 0.9rem; align-items: center; margin-bottom: 0.7rem; }
.student-avatar {
  width: 48px; height: 48px; border-radius: 50%;
  background: var(--red-light); color: var(--red);
  display: flex; align-items: center; justify-content: center;
  font-family: 'Source Serif 4', serif; font-weight: 600; font-size: 0.95rem;
  overflow: hidden; flex-shrink: 0;
}
.student-avatar img { width: 100%; height: 100%; object-fit: cover; }
.student-card-name { font-size: 0.87rem; font-weight: 600; color: var(--text); }
.student-card-role { font-size: 0.72rem; color: var(--light); }
.student-card-project { font-size: 0.78rem; color: var(--muted); line-height: 1.5; }

/* PUBLICATIONS */
#publications { border-bottom: 1px solid var(--border); }
.pub-list { display: flex; flex-direction: column; }
.pub-item {
  display: grid; grid-template-columns: 52px 1fr;
  gap: 1.5rem; padding: 1.4rem 0;
  border-bottom: 1px solid var(--border);
}
.pub-item:last-child { border-bottom: none; }
.pub-year { font-size: 0.78rem; font-weight: 500; color: var(--light); padding-top: 0.1rem; }
.pub-title { font-size: 0.9rem; font-weight: 500; color: var(--text); line-height: 1.5; margin-bottom: 0.25rem; }
.pub-authors { font-size: 0.8rem; color: var(--muted); margin-bottom: 0.2rem; }
.pub-authors strong { color: var(--text); font-weight: 500; }
.pub-journal { font-size: 0.8rem; color: var(--muted); font-style: italic; }
.pub-links { display: flex; gap: 0.6rem; margin-top: 0.5rem; }
.pub-link {
  font-size: 0.65rem; font-weight: 600; letter-spacing: 0.06em;
  text-transform: uppercase; color: var(--red); text-decoration: none;
  border: 1px solid var(--red-light); padding: 0.15rem 0.5rem;
  background: var(--red-light); transition: background 0.15s;
}
.pub-link:hover { background: #eedada; }
.empty-state { font-size: 0.85rem; color: var(--light); padding: 1rem 0; }

/* NEWS */
#news { background: var(--bg-alt); border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); }
.news-list { display: flex; flex-direction: column; }
.news-item {
  display: grid; grid-template-columns: 110px 1fr;
  gap: 2rem; padding: 1.35rem 0; align-items: start;
  border-bottom: 1px solid var(--border);
}
.news-item:last-child { border-bottom: none; }
.news-meta { display: flex; flex-direction: column; gap: 0.4rem; padding-top: 0.1rem; }
.news-date { font-size: 0.75rem; color: var(--light); }
.news-type {
  display: inline-block; font-size: 0.6rem; font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase;
  color: var(--red); background: var(--red-light);
  padding: 0.15rem 0.45rem; align-self: flex-start;
}
.news-item h3 { font-size: 0.88rem; font-weight: 600; margin-bottom: 0.3rem; }
.news-item h3 a { color: inherit; text-decoration: none; }
.news-item h3 a:hover { color: var(--red); }
.news-item p { font-size: 0.82rem; color: var(--muted); line-height: 1.65; }

/* CONTACT */
#contact { border-bottom: 1px solid var(--border); }
.contact-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 5rem; margin-top: 2rem; }
.contact-block h3 {
  font-family: 'Source Serif 4', serif;
  font-size: 1.1rem; font-weight: 600; margin-bottom: 0.7rem;
}
.contact-block p { font-size: 0.87rem; color: var(--muted); line-height: 1.8; margin-bottom: 1.25rem; }
.info-table { width: 100%; border-collapse: collapse; }
.info-table tr { border-bottom: 1px solid var(--border); }
.info-table tr:last-child { border-bottom: none; }
.info-table td { padding: 0.65rem 0; font-size: 0.85rem; vertical-align: top; }
.info-table td:first-child { color: var(--light); width: 80px; font-size: 0.72rem; font-weight: 500; text-transform: uppercase; letter-spacing: 0.06em; }
.info-table a { color: var(--text); text-decoration: none; }
.info-table a:hover { color: var(--red); }
.positions-list { display: flex; flex-direction: column; }
.position-row {
  display: flex; justify-content: space-between; align-items: center;
  padding: 0.9rem 0; border-bottom: 1px solid var(--border);
  gap: 1rem;
}
.position-row:first-child { border-top: 1px solid var(--border); }
.pos-title { font-size: 0.87rem; font-weight: 500; margin-bottom: 0.15rem; }
.pos-detail { font-size: 0.77rem; color: var(--muted); }
.pos-badge {
  font-size: 0.6rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase;
  color: #2a7a2a; background: #e8f5e9; padding: 0.2rem 0.55rem;
  border: 1px solid #c8e6c9; white-space: nowrap; flex-shrink: 0;
}

/* STUDENT PROFILE PAGE */
.profile-back { font-size: 0.78rem; color: var(--muted); text-decoration: none; display: inline-flex; align-items: center; gap: 0.4rem; margin-bottom: 2rem; }
.profile-back:hover { color: var(--red); }
.profile-header { display: grid; grid-template-columns: 140px 1fr; gap: 2.25rem; align-items: start; margin-bottom: 2.5rem; }
.profile-avatar {
  width: 140px; height: 140px; border-radius: 50%;
  background: var(--red-light); color: var(--red);
  display: flex; align-items: center; justify-content: center;
  font-family: 'Source Serif 4', serif; font-weight: 600; font-size: 2.4rem;
  overflow: hidden; flex-shrink: 0; border: 1px solid var(--border);
}
.profile-avatar img { width: 100%; height: 100%; object-fit: cover; }
.profile-name { font-family: 'Source Serif 4', serif; font-size: 1.9rem; font-weight: 600; margin-bottom: 0.3rem; }
.profile-role { font-size: 0.85rem; color: var(--red); font-weight: 500; margin-bottom: 0.6rem; }
.profile-project { font-size: 0.88rem; color: var(--muted); }
.profile-section { margin-bottom: 2.25rem; }
.profile-section h3 {
  font-size: 0.7rem; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase;
  color: var(--light); border-bottom: 1px solid var(--border); padding-bottom: 0.5rem; margin-bottom: 1rem;
}
.profile-section p { font-size: 0.9rem; color: var(--muted); line-height: 1.85; }
.edu-row { display: flex; justify-content: space-between; padding: 0.7rem 0; border-bottom: 1px solid var(--border); font-size: 0.87rem; }
.edu-row:last-child { border-bottom: none; }
.edu-degree { font-weight: 500; }
.edu-school { color: var(--light); }

/* FOOTER */
footer {
  background: var(--bg-dark); color: rgba(255,255,255,0.45);
  padding: 2.25rem 2.5rem; font-size: 0.77rem;
}
.footer-inner {
  max-width: 1060px; margin: 0 auto;
  display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;
}
.footer-logo {
  font-family: 'Source Serif 4', serif;
  font-size: 0.93rem; font-weight: 600; color: rgba(255,255,255,0.75);
}
.footer-logo span { color: var(--red); }
footer nav { position: static; background: none; border: none; padding: 0; height: auto; backdrop-filter: none; }
footer .nav-links { gap: 1.5rem; }
footer .nav-links a { font-size: 0.73rem; color: rgba(255,255,255,0.35); }
footer .nav-links a:hover { color: rgba(255,255,255,0.7); }

/* RESPONSIVE */
@media (max-width: 860px) {
  nav { padding: 0 1.25rem; }
  .nav-sub, .nav-divider { display: none; }
  .nav-links { gap: 1.25rem; }
  .section-wrap { padding: 3.5rem 1.25rem; }
  .hero-inner { grid-template-columns: 1fr; padding: 3rem 1.25rem; gap: 2.5rem; }
  .about-grid, .contact-grid { grid-template-columns: 1fr; gap: 2.5rem; }
  .projects-grid { grid-template-columns: 1fr; }
  .pi-block { grid-template-columns: 1fr; }
  .pub-item { grid-template-columns: 1fr; gap: 0.2rem; }
  .news-item { grid-template-columns: 1fr; gap: 0.5rem; }
  .profile-header { grid-template-columns: 1fr; text-align: left; }
  .footer-inner { flex-direction: column; gap: 1rem; }
  footer .nav-links { display: none; }
}

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  * { transition: none !important; }
}
