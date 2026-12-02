(function () {
'use strict';
var saved;
try { saved = localStorage.getItem('portfolio-theme'); } catch (_) {}
document.documentElement.dataset.theme = saved === 'light' || saved === 'dark' ? saved : (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
})();
