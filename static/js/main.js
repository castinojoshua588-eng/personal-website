// Joshua Jay Castino — Portfolio interactions.
(function () {
  'use strict';

  // ---- Theme toggle (persisted in localStorage) ----
  var root = document.documentElement;
  var savedTheme = localStorage.getItem('jc-theme');
  if (savedTheme) root.setAttribute('data-theme', savedTheme);
  var themeBtn = document.getElementById('themeToggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('jc-theme', next);
    });
  }

  // ---- Mobile nav toggle ----
  var menuBtn = document.getElementById('menuToggle');
  var navLinks = document.getElementById('navLinks');
  if (menuBtn && navLinks) {
    menuBtn.addEventListener('click', function () { navLinks.classList.toggle('open'); });
    navLinks.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { navLinks.classList.remove('open'); });
    });
  }

  // ---- Typing effect ----
  var roles = ['Python Developer', 'Web Developer', 'BSIT Student', 'Future Software Engineer'];
  var typingEl = document.getElementById('typingText');
  if (typingEl) {
    var roleIdx = 0, charIdx = 0, deleting = false;
    (function typeLoop() {
      var word = roles[roleIdx];
      typingEl.textContent = word.slice(0, charIdx);
      var delay = deleting ? 45 : 90;
      if (!deleting && charIdx === word.length) { delay = 1600; deleting = true; }
      else if (deleting && charIdx === 0) { deleting = false; roleIdx = (roleIdx + 1) % roles.length; delay = 400; }
      else { charIdx += deleting ? -1 : 1; }
      setTimeout(typeLoop, delay);
    })();
  }

  // ---- Project filtering ----
  var filterBtns = document.querySelectorAll('.filter-btn');
  var cards = document.querySelectorAll('.project-card');
  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      filterBtns.forEach(function (b) { b.classList.remove('active'); });
      btn.classList.add('active');
      var f = btn.getAttribute('data-filter');
      cards.forEach(function (card) {
        card.classList.toggle('hidden', f !== 'All' && card.getAttribute('data-category') !== f);
      });
    });
  });

  // ---- Project modal (loads JSON from /project/<slug>) ----
  var modal = document.getElementById('projectModal');
  var modalBody = document.getElementById('modalBody');
  var modalClose = document.getElementById('modalClose');
  function closeModal() { if (modal) { modal.classList.remove('open'); modal.setAttribute('aria-hidden', 'true'); } }
  if (modalClose) modalClose.addEventListener('click', closeModal);
  if (modal) modal.addEventListener('click', function (e) { if (e.target === modal) closeModal(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeModal(); });
  document.querySelectorAll('.view-details').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var slug = btn.getAttribute('data-slug');
      if (modalBody) modalBody.innerHTML = '<p>Loading project details...</p>';
      if (modal) { modal.classList.add('open'); modal.setAttribute('aria-hidden', 'false'); }
      fetch('/project/' + encodeURIComponent(slug))
        .then(function (r) { if (!r.ok) throw new Error('Not found'); return r.json(); })
        .then(function (p) {
          var tags = (p.tech || []).map(function (t) { return '<span class="tech-tag">' + t + '</span>'; }).join(' ');
          var demo = p.demo_url
            ? '<a class="btn btn-primary btn-sm" href="' + p.demo_url + '" target="_blank" rel="noopener">Live Demo</a>'
            : '<span class="btn btn-sm btn-disabled">Live Demo: Coming soon</span>';
          var gh = p.github_url
            ? '<a class="btn btn-outline btn-sm" href="' + p.github_url + '" target="_blank" rel="noopener">GitHub</a>'
            : '<span class="btn btn-sm btn-disabled">GitHub: Coming soon</span>';
          if (modalBody) {
            modalBody.innerHTML =
              '<span class="status-badge" style="position:static">' + p.status + '</span>' +
              '<h3>' + p.title + '</h3>' +
              '<p>' + p.description + '</p>' +
              '<p><strong>Category:</strong> ' + p.category + '</p>' +
              '<div class="tech-tags">' + tags + '</div>' +
              '<div class="modal-links">' + demo + gh + '</div>' +
              '<p class="muted small">Demo and GitHub links appear only when a real link is added in data.py.</p>';
          }
        })
        .catch(function () {
          if (modalBody) modalBody.innerHTML = '<p>Could not load this project. Please try again.</p>';
        });
    });
  });

  // ---- Animated counters + skill bars + scroll reveal ----
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      var el = entry.target;
      el.classList.add('visible');
      if (el.classList.contains('stat-num') && !el.dataset.done) {
        el.dataset.done = '1';
        var target = parseInt(el.getAttribute('data-count'), 10) || 0;
        var start = null;
        (function tick(ts) {
          if (!start) start = ts;
          var prog = Math.min((ts - start) / 1200, 1);
          el.textContent = Math.round(target * prog);
          if (prog < 1) requestAnimationFrame(tick);
        })(performance.now());
        requestAnimationFrame(function (ts) { /* warm-up frame, no-op */ });
      }
      if (el.classList.contains('skill-group')) {
        el.querySelectorAll('.skill-fill').forEach(function (fill) {
          fill.style.width = (fill.getAttribute('data-level') || 0) + '%';
        });
      }
      observer.unobserve(el);
    });
  }, { threshold: 0.15 });
  document.querySelectorAll('.reveal, .stat-num, .skill-group').forEach(function (el) { observer.observe(el); });

  // ---- Contact form (fetch POST to /contact) ----
  var form = document.getElementById('contactForm');
  var statusEl = document.getElementById('formStatus');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var payload = {
        name: document.getElementById('cname').value.trim(),
        email: document.getElementById('cemail').value.trim(),
        message: document.getElementById('cmsg').value.trim()
      };
      if (!payload.name || !payload.email || !payload.message) {
        if (statusEl) { statusEl.textContent = 'Please fill in all fields.'; statusEl.className = 'form-status err'; }
        return;
      }
      fetch('/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (statusEl) {
            statusEl.textContent = res.j.message || (res.ok ? 'Message sent!' : 'Something went wrong.');
            statusEl.className = 'form-status ' + (res.ok ? 'ok' : 'err');
          }
          if (res.ok) form.reset();
        })
        .catch(function () {
          if (statusEl) { statusEl.textContent = 'Could not send. Please try again.'; statusEl.className = 'form-status err'; }
        });
    });
  }
})();
