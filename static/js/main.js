/* JavaScript vanilla: hanya untuk menu navigasi di layar kecil.
   Tanpa JavaScript, daftar tautan tetap terlihat dan bisa dipakai. */
(function () {
  'use strict';

  var button = document.querySelector('[data-menu-button]');
  var panel = document.getElementById('menu-situs');
  var label = document.querySelector('[data-menu-label]');
  if (!button || !panel || !label) return;

  function setOpen(open) {
    button.setAttribute('aria-expanded', String(open));
    panel.setAttribute('data-open', String(open));
    label.textContent = open ? 'Tutup' : 'Menu';
  }

  button.addEventListener('click', function () {
    setOpen(button.getAttribute('aria-expanded') !== 'true');
  });

  // Escape menutup menu dan mengembalikan fokus ke tombol.
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && button.getAttribute('aria-expanded') === 'true') {
      setOpen(false);
      button.focus();
    }
  });

  // Menutup menu setelah memilih tautan (berguna untuk tautan #anchor).
  panel.addEventListener('click', function (event) {
    if (event.target.closest('a')) setOpen(false);
  });

  // Kembali ke tata letak desktop: pastikan state menu bersih.
  var desktop = window.matchMedia('(min-width: 48rem)');
  var onChange = function (e) {
    if (e.matches) setOpen(false);
  };
  if (desktop.addEventListener) desktop.addEventListener('change', onChange);
  else desktop.addListener(onChange);
})();

/* Gerak di Home: tombol jeda pita minat dan reveal saat scroll.
   Keduanya opsional; tanpa JS, semua konten tetap terlihat. */
(function () {
  'use strict';

  var ticker = document.querySelector('[data-ticker]');
  var toggle = document.querySelector('[data-ticker-toggle]');
  var text = document.querySelector('[data-ticker-label]');
  if (ticker && toggle && text) {
    toggle.addEventListener('click', function () {
      var paused = !ticker.classList.contains('is-paused');
      ticker.classList.toggle('is-paused', paused);
      toggle.setAttribute('aria-pressed', String(paused));
      text.textContent = paused ? 'Putar' : 'Jeda';
    });
  }

  var items = document.querySelectorAll('[data-reveal]');
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!items.length || calm || !('IntersectionObserver' in window)) return;

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });

  document.documentElement.classList.add('reveal-ready');
  items.forEach(function (el) { io.observe(el); });
})();

/* Lightbox untuk foto dan sertifikat. Tanpa JavaScript, tautan foto membuka gambar penuh. */
(function () {
  'use strict';

  var links = Array.prototype.slice.call(document.querySelectorAll('a[data-lightbox]'));
  if (!links.length || typeof HTMLDialogElement === 'undefined') return;

  var dialog = document.createElement('dialog');
  dialog.className = 'lightbox';
  dialog.setAttribute('aria-label', 'Penampil foto');
  dialog.innerHTML =
    '<div class="lightbox__inner">' +
      '<div class="lightbox__bar">' +
        '<span class="lightbox__count" data-lb-count aria-live="polite"></span>' +
        '<button type="button" class="lightbox__btn" data-lb-close>Tutup</button>' +
      '</div>' +
      '<div class="lightbox__stage" data-lb-stage>' +
        '<img class="lightbox__img" alt="" data-lb-img>' +
      '</div>' +
      '<div class="lightbox__foot">' +
        '<p class="lightbox__caption" data-lb-caption></p>' +
        '<div class="lightbox__nav">' +
          '<button type="button" class="lightbox__btn" data-lb-prev aria-label="Foto sebelumnya">&larr;</button>' +
          '<button type="button" class="lightbox__btn" data-lb-next aria-label="Foto berikutnya">&rarr;</button>' +
        '</div>' +
      '</div>' +
    '</div>';
  document.body.appendChild(dialog);

  var img = dialog.querySelector('[data-lb-img]');
  var stage = dialog.querySelector('[data-lb-stage]');
  var caption = dialog.querySelector('[data-lb-caption]');
  var count = dialog.querySelector('[data-lb-count]');
  var prev = dialog.querySelector('[data-lb-prev]');
  var next = dialog.querySelector('[data-lb-next]');
  var group = [];
  var index = 0;
  var opener = null;

  function show(i) {
    index = i;
    var a = group[i];
    stage.classList.remove('is-zoomed');
    img.src = a.href;
    img.alt = a.querySelector('img') ? a.querySelector('img').alt : '';
    caption.textContent = a.getAttribute('data-caption') || '';
    count.textContent = (i + 1) + ' / ' + group.length;
    prev.disabled = i === 0;
    next.disabled = i === group.length - 1;
    var single = group.length < 2;
    prev.hidden = single;
    next.hidden = single;
    // Muat tetangga lebih dulu supaya perpindahan terasa instan.
    [i - 1, i + 1].forEach(function (n) {
      if (group[n]) (new Image()).src = group[n].href;
    });
  }

  function open(a) {
    var name = a.getAttribute('data-lightbox');
    group = links.filter(function (l) { return l.getAttribute('data-lightbox') === name; });
    opener = a;
    show(group.indexOf(a));
    dialog.showModal();
    dialog.querySelector('[data-lb-close]').focus();
  }

  links.forEach(function (a) {
    a.addEventListener('click', function (event) {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.button === 1) return;
      event.preventDefault();
      open(a);
    });
  });

  dialog.querySelector('[data-lb-close]').addEventListener('click', function () { dialog.close(); });
  prev.addEventListener('click', function () { if (index > 0) show(index - 1); });
  next.addEventListener('click', function () { if (index < group.length - 1) show(index + 1); });
  img.addEventListener('click', function () { stage.classList.toggle('is-zoomed'); });

  // Klik di area kosong (di luar gambar dan tombol) menutup.
  stage.addEventListener('click', function (event) {
    if (event.target === stage) dialog.close();
  });

  dialog.addEventListener('keydown', function (event) {
    if (event.key === 'ArrowLeft' && index > 0) { show(index - 1); event.preventDefault(); }
    if (event.key === 'ArrowRight' && index < group.length - 1) { show(index + 1); event.preventDefault(); }
  });

  // Escape ditangani <dialog>; setelah tertutup, fokus kembali ke foto yang dibuka.
  dialog.addEventListener('close', function () {
    img.removeAttribute('src');
    if (opener) opener.focus();
  });
})();

/* Filter kategori proyek: tanpa JavaScript semua proyek tetap terlihat. */
(function () {
  'use strict';

  var bar = document.querySelector('[data-filter]');
  if (!bar) return;
  var status = document.querySelector('[data-filter-status]');
  var buttons = Array.prototype.slice.call(bar.querySelectorAll('[data-filter-value]'));
  var items = Array.prototype.slice.call(document.querySelectorAll('.project[data-category]'));
  bar.hidden = false;

  function apply(value) {
    var shown = 0;
    items.forEach(function (item) {
      var match = value === 'all' || item.getAttribute('data-category') === value;
      item.hidden = !match;
      if (match) shown += 1;
    });
    buttons.forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-filter-value') === value));
    });
    if (status) status.textContent = shown + ' proyek ditampilkan';
  }

  buttons.forEach(function (b) {
    b.addEventListener('click', function () { apply(b.getAttribute('data-filter-value')); });
  });

  // Tautan langsung ke satu proyek (#slug) harus selalu menemukan proyeknya.
  function reveal() {
    var target = location.hash && document.getElementById(location.hash.slice(1));
    if (target && target.hidden) apply('all');
  }
  window.addEventListener('hashchange', reveal);
  reveal();
})();

/* Tombol salin email di halaman Contact. */
(function () {
  'use strict';

  var btn = document.querySelector('[data-copy]');
  var status = document.querySelector('[data-copy-status]');
  if (!btn || !navigator.clipboard) return;
  btn.hidden = false;

  btn.addEventListener('click', function () {
    navigator.clipboard.writeText(btn.getAttribute('data-copy')).then(function () {
      btn.textContent = 'Tersalin';
      if (status) status.textContent = 'Alamat email disalin ke clipboard';
      setTimeout(function () { btn.textContent = 'Salin email'; }, 2000);
    }, function () {
      if (status) status.textContent = 'Gagal menyalin. Salin alamat email secara manual.';
    });
  });
})();
