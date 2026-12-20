(function () {
  var cfg = window.SITE || {};
  window.dataLayer = window.dataLayer || [];

  /* ---- Tracking helper: sends one event to GTM, Google Ads and Meta (whichever is installed) ---- */
  function track(name, data) {
    data = data || {};
    window.dataLayer.push(Object.assign({ event: name }, data));
    if (window.fbq) {
      if (name === 'generate_lead') fbq('track', 'Lead', data);
      else fbq('track', 'Contact', { method: name });
    }
  }
  window.trackEvent = track;

  /* ---- Click tracking: every call / WhatsApp / email click ---- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var where = a.getAttribute('data-loc') || 'page';
    if (href.indexOf('tel:') === 0) track('call_click', { click_location: where });
    else if (href.indexOf('wa.me') > -1) track('whatsapp_click', { click_location: where });
    else if (href.indexOf('mailto:') === 0) track('email_click', { click_location: where });
  });

  /* ---- Mobile menu ---- */
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
      document.documentElement.style.overflow = open ? 'hidden' : '';
    });
  }
  document.querySelectorAll('.dd > button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dd = btn.parentElement;
      var open = dd.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.dd.open').forEach(function (dd) {
      if (!dd.contains(e.target) && window.innerWidth > 991) dd.classList.remove('open');
    });
  });

  /* ---- Reveal on scroll ---- */
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---- Autoplay muted videos only while on screen ---- */
  var autoVids = document.querySelectorAll('video[data-autoplay]');
  if ('IntersectionObserver' in window && autoVids.length) {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting) {
          if (v.preload === 'none') { v.preload = 'auto'; }
          var p = v.play(); if (p && p.catch) p.catch(function () {});
        } else { v.pause(); }
      });
    }, { threshold: 0.35 });
    autoVids.forEach(function (v) { vio.observe(v); });
  }
  document.querySelectorAll('video').forEach(function (v) {
    v.addEventListener('play', function () {
      if (!v.dataset.tracked && !v.muted) { v.dataset.tracked = 1; track('video_play', { video: v.dataset.name || '' }); }
    });
  });

  /* ---- Gallery lightbox ---- */
  var links = Array.prototype.slice.call(document.querySelectorAll('[data-lightbox]'));
  if (links.length) {
    var lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-label', 'Photo viewer');
    lb.innerHTML = '<button class="lb-btn lb-close" aria-label="Close">&#10005;</button>' +
      '<button class="lb-btn lb-prev" aria-label="Previous">&#8249;</button>' +
      '<img alt=""><button class="lb-btn lb-next" aria-label="Next">&#8250;</button>';
    document.body.appendChild(lb);
    var img = lb.querySelector('img'), idx = 0;
    function show(i) {
      idx = (i + links.length) % links.length;
      img.src = links[idx].getAttribute('href');
      img.alt = (links[idx].querySelector('img') || {}).alt || '';
    }
    function close() { lb.classList.remove('open'); document.documentElement.style.overflow = ''; }
    links.forEach(function (a, i) {
      a.addEventListener('click', function (e) {
        e.preventDefault(); show(i); lb.classList.add('open'); document.documentElement.style.overflow = 'hidden';
      });
    });
    lb.querySelector('.lb-close').onclick = close;
    lb.querySelector('.lb-prev').onclick = function () { show(idx - 1); };
    lb.querySelector('.lb-next').onclick = function () { show(idx + 1); };
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
  }

  /* ---- Quote forms ---- */
  document.querySelectorAll('form[data-quote]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var fd = new FormData(form);
      var name = (fd.get('name') || '').toString().trim();
      var phone = (fd.get('phone') || '').toString().replace(/[^0-9]/g, '');
      var err = form.querySelector('.form-error');
      if (phone.length > 10 && phone.indexOf('91') === 0) phone = phone.slice(-10);
      if (!name || phone.length !== 10) {
        if (err) { err.textContent = 'Please enter your name and a 10-digit mobile number.'; err.style.display = 'block'; }
        return;
      }
      if (err) err.style.display = 'none';
      var area = (fd.get('area') || '').toString();
      if (area === '__other') area = (fd.get('area_other') || '').toString().trim() || 'Other area';
      var type = (fd.get('type') || '').toString();
      var msg = (fd.get('message') || '').toString();
      var text = 'Hi, I need a quote for invisible grills.\n' +
        'Name: ' + name + '\nPhone: ' + phone +
        (area ? '\nArea: ' + area : '') + (type ? '\nFor: ' + type : '') + (msg ? '\nDetails: ' + msg : '') +
        '\n(Sent from website: ' + document.title + ')';
      var wa = 'https://wa.me/' + cfg.whatsapp + '?text=' + encodeURIComponent(text);

      track('generate_lead', { form_location: form.getAttribute('data-quote') || 'page', service_area: area });

      var done = function () {
        try { sessionStorage.setItem('waLink', wa); sessionStorage.setItem('leadName', name); } catch (x) {}
        window.location.href = cfg.base + 'thank-you/' + (cfg.preview ? 'index.html' : '');
      };
      if (cfg.formEndpoint) {
        var payload = { name: name, phone: phone, area: area, type: type, message: msg, page: location.pathname };
        fetch(cfg.formEndpoint, {
          method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
          body: JSON.stringify(payload)
        }).then(done, done);
        setTimeout(done, 2500);
      } else { done(); }
    });
  });

  /* ---- Thank-you page: send the details on WhatsApp ---- */
  var waBtn = document.getElementById('waContinue');
  if (waBtn) {
    var link = null, nm = '';
    try { link = sessionStorage.getItem('waLink'); nm = sessionStorage.getItem('leadName') || ''; } catch (x) {}
    if (link) {
      waBtn.href = link;
      var hi = document.getElementById('leadName');
      if (hi && nm) hi.textContent = ', ' + nm;
      setTimeout(function () { window.location.href = link; }, 1800);
    }
  }

  /* ---- Year ---- */
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

/* ---- Hero photo slider (changes every 5 seconds, like the reference site) ---- */
(function () {
  var slides = document.querySelectorAll('.hero-bg.slider .slide');
  if (slides.length < 2 || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var i = 0;
  setInterval(function () {
    slides[i].classList.remove('on');
    i = (i + 1) % slides.length;
    slides[i].classList.add('on');
  }, 5000);
})();

/* ---- Numbers count up when the stats band comes on screen ---- */
(function () {
  var nums = document.querySelectorAll('[data-count]');
  if (!nums.length || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      io.unobserve(en.target);
      var el = en.target, txt = el.getAttribute('data-count');
      var target = parseInt(txt, 10), suffix = txt.replace(/^[0-9]+/, '');
      if (isNaN(target)) return;
      var start = null;
      function step(ts) {
        if (!start) start = ts;
        var k = Math.min((ts - start) / 1400, 1);
        el.textContent = Math.round(target * k) + suffix;
        if (k < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    });
  }, { threshold: 0.5 });
  nums.forEach(function (n) { io.observe(n); });
})();

/* ---- Smart phone call bar ----
   Hidden while the hero's own Call / WhatsApp buttons are on screen, while the
   footer contact list is showing, and while scrolling down. Comes back when the
   visitor scrolls up or stops scrolling for a moment. */
(function () {
  var bar = document.querySelector('.mbar');
  if (!bar) return;
  var heroCta = document.querySelector('.hero .btn-call');
  var footer = document.querySelector('.footer');
  var heroVisible = !!heroCta, footerVisible = false, scrollingDown = false, typing = false;
  var lastY = window.scrollY, idle;
  function update() { bar.classList.toggle('mbar-hide', heroVisible || footerVisible || scrollingDown || typing); }
  if ('IntersectionObserver' in window) {
    if (heroCta) new IntersectionObserver(function (e) { heroVisible = e[0].isIntersecting; update(); }).observe(heroCta);
    if (footer) new IntersectionObserver(function (e) { footerVisible = e[0].isIntersecting; update(); }, { rootMargin: '0px 0px -35% 0px' }).observe(footer);
  } else { heroVisible = false; }
  window.addEventListener('scroll', function () {
    var y = window.scrollY;
    if (Math.abs(y - lastY) < 6) return;
    scrollingDown = y > lastY && y > 200;
    lastY = y;
    update();
    clearTimeout(idle);
    idle = setTimeout(function () { scrollingDown = false; update(); }, 1200);
  }, { passive: true });
  document.addEventListener('focusin', function (e) { if (e.target.matches && e.target.matches('input,select,textarea')) { typing = true; update(); } });
  document.addEventListener('focusout', function () { typing = false; update(); });
  update();
})();

/* "Other area": show a box the customer can type into */
(function () {
  document.querySelectorAll('form[data-quote] select[name="area"]').forEach(function (sel) {
    var box = sel.parentNode.querySelector('.area-other');
    if (!box) return;
    sel.addEventListener('change', function () {
      var other = sel.value === '__other';
      box.hidden = !other;
      if (other) box.focus();
    });
  });
})();
