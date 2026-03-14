/* ════════════════════════════════════════════════
   Samridh S Shetty v4 — main.js
   ════════════════════════════════════════════════ */

/* ── Cursor ──────────────────────────────────────── */
const cur  = document.getElementById('cur');
const ring = document.getElementById('cur-ring');
let mx = window.innerWidth/2, my = window.innerHeight/2, rx = mx, ry = my;

document.addEventListener('mousemove', e => {
  mx = e.clientX; my = e.clientY;
  cur.style.left = mx + 'px'; cur.style.top = my + 'px';
});
(function lerpRing() {
  rx += (mx - rx) * .12; ry += (my - ry) * .12;
  ring.style.left = rx + 'px'; ring.style.top = ry + 'px';
  requestAnimationFrame(lerpRing);
})();
document.addEventListener('mouseleave', () => { cur.style.opacity='0'; ring.style.opacity='0'; });
document.addEventListener('mouseenter', () => { cur.style.opacity='1'; ring.style.opacity='1'; });


/* ── Header scroll ───────────────────────────────── */
const hdr   = document.getElementById('hdr');
const navAs = document.querySelectorAll('.nl:not(.resume-btn)');
const secs  = ['hero','about','projects','experience','gallery','contact'];

function onScroll() {
  hdr.classList.toggle('scrolled', window.scrollY > 30);
  let active = '';
  for (let i = secs.length-1; i >= 0; i--) {
    const el = document.getElementById(secs[i]);
    if (el && el.getBoundingClientRect().top <= 80) { active = secs[i]; break; }
  }
  navAs.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#'+active));
}
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();


/* ── Hamburger ───────────────────────────────────── */
const hbg   = document.getElementById('hbg');
const navEl = document.getElementById('nav-links');
hbg.addEventListener('click', () => navEl.classList.toggle('open'));
navEl.querySelectorAll('a').forEach(a => a.addEventListener('click', () => navEl.classList.remove('open')));


/* ── Hero name slide-up entrance ─────────────────── */
document.querySelectorAll('.reveal-line span').forEach((el, i) => {
  el.style.transition = `transform .95s cubic-bezier(.16,1,.3,1) ${.1 + i * .14}s`;
  requestAnimationFrame(() => requestAnimationFrame(() => { el.style.transform = 'translateY(0)'; }));
});


/* ── Scroll reveal ───────────────────────────────── */
const io = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  });
}, { threshold: 0.1 });
document.querySelectorAll('.fade-in').forEach(el => io.observe(el));


/* ── Count-up numbers ────────────────────────────── */
function countUp(el, target, suffix='', dur=1800) {
  let start = null;
  const step = ts => {
    if (!start) start = ts;
    const p = Math.min((ts - start) / dur, 1);
    el.textContent = Math.floor((1 - Math.pow(1-p, 3)) * target) + suffix;
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}
const statsIO = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.querySelectorAll('[data-countup]').forEach(el =>
      countUp(el, parseInt(el.dataset.countup,10), el.dataset.suffix||'')
    );
    statsIO.unobserve(e.target);
  });
}, { threshold: 0.3 });
const statsBar = document.querySelector('.stats-bar');
if (statsBar) statsIO.observe(statsBar);


/* ── Contact form ────────────────────────────────── */
const form    = document.getElementById('cform');
const fsub    = document.getElementById('fsub');
const fstatus = document.getElementById('fstatus');
if (form) {
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const name    = form.elements['name'].value.trim();
    const email   = form.elements['email'].value.trim();
    const message = form.elements['message'].value.trim();
    if (!name || !email || !message) {
      fstatus.textContent = '→ Please fill all fields.';
      fstatus.className = 'err'; return;
    }
    fsub.disabled = true; fsub.textContent = 'Sending…';
    fstatus.textContent = ''; fstatus.className = '';
    try {
      const res  = await fetch('/api/contact', {
        method:'POST', headers:{'Content-Type':'application/json'},
        body: JSON.stringify({ name, email, message }),
      });
      const data = await res.json();
      if (data.ok) {
        fstatus.textContent = '→ Message received! I\'ll get back to you.';
        fstatus.className = 'ok'; form.reset();
      } else {
        fstatus.textContent = '→ ' + (data.error || 'Something went wrong.');
        fstatus.className = 'err';
      }
    } catch {
      fstatus.textContent = '→ Network error — try again.';
      fstatus.className = 'err';
    } finally {
      fsub.disabled = false; fsub.textContent = 'Send Message →';
    }
  });
}
