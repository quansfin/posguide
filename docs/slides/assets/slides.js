/* Điều khiển trình chiếu: phím ←/→, F toàn màn hình, S ghi chú giảng viên, O danh sách slide, P in PDF; vuốt trên cảm ứng. */
(function () {
  var deck = document.getElementById('deck');
  var slides = [].slice.call(deck.querySelectorAll('.slide'));
  var foot = deck.getAttribute('data-foot') || '';
  var cur = 0, notesWin = null, t0 = Date.now();

  slides.forEach(function (s, i) {
    var f = document.createElement('div');
    f.className = 'foot';
    f.innerHTML = '<span>' + foot + '</span><span>' + (i + 1) + ' / ' + slides.length + '</span>';
    s.appendChild(f);
  });

  // địa chỉ quiz hiển thị đầy đủ (tính theo nơi đang mở slide)
  [].forEach.call(document.querySelectorAll('.qurl[data-href]'), function (el) {
    var u = new URL(el.getAttribute('data-href'), location.href).href;
    el.innerHTML = '<a href="' + u + '" target="_blank" style="color:inherit;text-decoration:none">' + u.replace(/^https?:\/\//, '') + '</a>';
  });

  // câu hỏi: bấm phương án để hiện đáp án
  [].forEach.call(document.querySelectorAll('.slide.quiz'), function (s) {
    [].forEach.call(s.querySelectorAll('.opts li'), function (li) {
      li.addEventListener('click', function () {
        [].forEach.call(s.querySelectorAll('.opts li'), function (x) { if (x.dataset.ok === '1') x.classList.add('right'); });
        if (li.dataset.ok !== '1') li.classList.add('wrong');
        s.classList.add('shown');
      });
    });
  });

  var prog = document.createElement('div'); prog.className = 'progress'; document.body.appendChild(prog);
  var ctl = document.createElement('div'); ctl.className = 'ctl';
  ctl.innerHTML = '<button data-a="prev">◀</button><button data-a="next">▶</button><button data-a="ov">☰ Mục lục</button>' +
    '<button data-a="notes">Ghi chú (S)</button><button data-a="fs">Toàn màn hình (F)</button><button data-a="print">PDF (P)</button>';
  document.body.appendChild(ctl);
  ctl.addEventListener('click', function (ev) {
    var a = ev.target.getAttribute('data-a');
    if (a === 'prev') go(cur - 1); else if (a === 'next') go(cur + 1); else if (a === 'ov') toggleOv();
    else if (a === 'notes') openNotes(); else if (a === 'fs') fullscreen(); else if (a === 'print') window.print();
  });

  var ov = document.createElement('div'); ov.className = 'ov';
  ov.innerHTML = '<h2>Danh sách slide</h2><ol>' + slides.map(function (s, i) {
    return '<li data-i="' + i + '">' + (s.getAttribute('data-title') || ('Slide ' + (i + 1))) + '</li>';
  }).join('') + '</ol>';
  document.body.appendChild(ov);
  ov.addEventListener('click', function (ev) {
    var i = ev.target.getAttribute('data-i');
    if (i !== null) { go(+i); }
    toggleOv(false);
  });
  function toggleOv(on) {
    on = on === undefined ? !ov.classList.contains('on') : on;
    ov.classList.toggle('on', on);
    [].forEach.call(ov.querySelectorAll('li'), function (li) { li.classList.toggle('cur', +li.dataset.i === cur); });
  }

  function fit() {
    var sc = Math.min(window.innerWidth / 1280, window.innerHeight / 720);
    deck.style.transform = 'translate(-50%,-50%) scale(' + sc + ')';
    deck.style.transformOrigin = 'center center';
  }

  function go(i) {
    i = Math.max(0, Math.min(slides.length - 1, i));
    slides[cur].classList.remove('active');
    cur = i;
    slides[cur].classList.add('active');
    prog.style.width = ((cur + 1) / slides.length * 100) + '%';
    if (location.hash !== '#' + (cur + 1)) history.replaceState(null, '', '#' + (cur + 1));
    updateNotes();
  }

  function fullscreen() {
    if (!document.fullscreenElement) document.documentElement.requestFullscreen && document.documentElement.requestFullscreen();
    else document.exitFullscreen && document.exitFullscreen();
  }

  function openNotes() {
    notesWin = window.open('', 'pos-notes', 'width=760,height=640');
    if (!notesWin) return;
    notesWin.document.title = 'Ghi chú giảng viên';
    notesWin.document.body.innerHTML = '';
    var st = notesWin.document.createElement('style');
    st.textContent = 'body{font-family:Segoe UI,Roboto,Arial,sans-serif;margin:16px 22px;color:#1F2937}' +
      '#bar{display:flex;justify-content:space-between;font-size:15px;color:#5A6573;border-bottom:3px solid #FDB813;padding-bottom:6px}' +
      'h1{font-size:22px;color:#002F5E;margin:10px 0}#n{font-size:17px;line-height:1.45}#nx{margin-top:18px;font-size:14px;color:#5A6573}' +
      'h4{margin:12px 0 4px;color:#005299}';
    notesWin.document.head.appendChild(st);
    notesWin.document.body.innerHTML = '<div id="bar"><span id="pg"></span><span id="tm"></span></div><h1 id="tt"></h1><div id="n"></div><div id="nx"></div>';
    notesWin.document.addEventListener('keydown', key);
    updateNotes();
  }
  function updateNotes() {
    if (!notesWin || notesWin.closed) return;
    var d = notesWin.document, s = slides[cur], n = s.querySelector('aside.notes');
    d.getElementById('pg').textContent = 'Slide ' + (cur + 1) + ' / ' + slides.length;
    d.getElementById('tt').textContent = s.getAttribute('data-title') || '';
    d.getElementById('n').innerHTML = n ? n.innerHTML : '<em>Không có ghi chú.</em>';
    var nx = slides[cur + 1];
    d.getElementById('nx').textContent = nx ? 'Tiếp theo: ' + nx.getAttribute('data-title') : 'Slide cuối';
  }
  setInterval(function () {
    if (!notesWin || notesWin.closed) return;
    var s = Math.floor((Date.now() - t0) / 1000);
    notesWin.document.getElementById('tm').textContent = 'Đã trình bày ' + Math.floor(s / 60) + ' phút ' + ('0' + s % 60).slice(-2) + ' giây';
  }, 1000);

  function key(ev) {
    if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
    var k = ev.key;
    if (k === 'ArrowRight' || k === 'PageDown' || k === ' ' || k === 'ArrowDown' || k === 'Enter') { go(cur + 1); ev.preventDefault(); }
    else if (k === 'ArrowLeft' || k === 'PageUp' || k === 'ArrowUp' || k === 'Backspace') { go(cur - 1); ev.preventDefault(); }
    else if (k === 'Home') go(0); else if (k === 'End') go(slides.length - 1);
    else if (k === 'f' || k === 'F') fullscreen();
    else if (k === 's' || k === 'S') openNotes();
    else if (k === 'o' || k === 'O' || k === 'Escape') toggleOv(k === 'Escape' ? false : undefined);
    else if (k === 'p' || k === 'P') window.print();
  }
  document.addEventListener('keydown', key);

  var tx = null;
  document.addEventListener('touchstart', function (ev) { tx = ev.touches[0].clientX; }, { passive: true });
  document.addEventListener('touchend', function (ev) {
    if (tx === null) return;
    var dx = ev.changedTouches[0].clientX - tx; tx = null;
    if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1));
  });

  window.addEventListener('resize', fit);
  window.addEventListener('hashchange', function () { var n = parseInt(location.hash.slice(1), 10); if (n && n - 1 !== cur) go(n - 1); });
  fit();
  slides[0].classList.add('active');
  var start = parseInt(location.hash.slice(1), 10);
  go(start ? start - 1 : 0);
})();
