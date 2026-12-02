(function () {
'use strict';
const root = document.documentElement;
const theme = document.querySelector('.theme-toggle');
const labelTheme = () => {
  const label = 'Switch to ' + (root.dataset.theme === 'dark' ? 'light' : 'dark') + ' theme';
  theme.setAttribute('aria-label', label);
  theme.title = label;
  theme.querySelector('.theme-label').textContent = label;
};
theme.hidden = false;
labelTheme();
theme.addEventListener('click', () => {
  root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('portfolio-theme', root.dataset.theme); } catch (_) {}
  labelTheme();
});
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', event => {
  let saved;
  try { saved = localStorage.getItem('portfolio-theme'); } catch (_) {}
  if (!saved) { root.dataset.theme = event.matches ? 'dark' : 'light'; labelTheme(); }
});
const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('#primary-nav');
menu.hidden = false;
const closeMenu = () => { menu.setAttribute('aria-expanded', 'false'); nav.classList.remove('is-open'); };
menu.addEventListener('click', () => {
  const open = menu.getAttribute('aria-expanded') !== 'true';
  menu.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('is-open', open);
});
document.addEventListener('keydown', event => { if (event.key === 'Escape' && nav.classList.contains('is-open')) { closeMenu(); menu.focus(); } });
document.addEventListener('click', event => { if (!event.target.closest('.header-inner')) closeMenu(); });
nav.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
document.querySelectorAll('[data-filter-group]').forEach(group => {
  const controls = group.querySelector('.filter-controls');
  const cards = group.querySelectorAll('[data-category]');
  const status = group.querySelector('[data-filter-status]');
  controls.hidden = false;
  controls.addEventListener('click', event => {
    const button = event.target.closest('[data-filter]');
    if (!button) return;
    controls.querySelectorAll('button').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    let visible = 0;
    cards.forEach(card => { card.hidden = button.dataset.filter !== 'all' && card.dataset.category !== button.dataset.filter; if (!card.hidden) visible++; });
    status.textContent = visible + (visible === 1 ? ' project shown' : ' projects shown');
  });
});
document.querySelectorAll('[data-copy-citation]').forEach(button => {
  button.hidden = false;
  button.addEventListener('click', async () => {
    const citation = document.getElementById(button.dataset.copyCitation);
    const status = button.parentElement.querySelector('[role="status"]');
    try { await navigator.clipboard.writeText(citation.textContent.trim()); status.textContent = 'Citation copied.'; }
    catch (_) { citation.closest('details').open = true; status.textContent = 'Select and copy the citation below.'; }
  });
});
})();
