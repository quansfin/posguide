/* Quiz theo quy trình / theo đối tượng. Dữ liệu: window.QUIZ_E2E (quiz-e2e-data.js, sinh tự động).
   Địa chỉ: #qt-06 = quiz quy trình 6 (10 câu); #dt-diem-ban | #dt-tinh | #dt-tct = bài cuối theo đối tượng (20 câu). */
(function () {
  var D = window.QUIZ_E2E, app = document.getElementById('qe-app');
  if (!D || !app) return;
  var PASS = 0.8, KEY = 'pos-quiz-history';
  function esc(s) { var d = document.createElement('div'); d.textContent = s == null ? '' : s; return d.innerHTML; }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function load(k, d) { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  var opts = '<optgroup label="Bài kiểm tra cuối theo đối tượng (20 câu)">' + D.auds.map(function (a) {
    return '<option value="dt-' + a.slug + '">Bài cuối – ' + esc(a.ten) + '</option>'; }).join('') + '</optgroup>' +
    '<optgroup label="Quiz theo quy trình (10 câu)">' + D.procs.map(function (p) {
      var n = ('0' + p.i).slice(-2);
      return '<option value="qt-' + n + '">' + n + '. ' + esc(p.ten) + '</option>'; }).join('') + '</optgroup>';
  var me = load('pos-quiz-me', {});
  app.innerHTML =
    '<div class="qz-bar qe-who"><label>Họ tên <input id="qe-name" value="' + esc(me.name || '') + '"></label>' +
    '<label>Đơn vị <input id="qe-unit" value="' + esc(me.unit || '') + '"></label></div>' +
    '<div class="qz-bar"><label>Bài: <select id="qe-sel">' + opts + '</select></label>' +
    '<button class="md-button" id="qe-new">Làm bài mới</button></div>' +
    '<div id="qe-list"></div>' +
    '<p><button class="md-button md-button--primary" id="qe-check">Chấm điểm</button> ' +
    '<button class="md-button" id="qe-dl" style="display:none">Tải kết quả (CSV)</button></p>' +
    '<div id="qe-score"></div><div id="qe-hist"></div>';
  var sel = document.getElementById('qe-sel'), cur = [], checked = false;

  function pool(v) {
    if (v.indexOf('qt-') === 0) {
      var p = D.procs[parseInt(v.slice(3), 10) - 1];
      var qq = p.x ? p.qs.slice() : p.qs.filter(function (q) { return !q.x; });
      return { title: 'Quy trình ' + v.slice(3) + '. ' + p.ten, n: 10, qs: qq };
    }
    var a = D.auds.filter(function (x) { return 'dt-' + x.slug === v; })[0];
    var qs = [];
    // bài cuối: mỗi quy trình có cấp này tham gia góp câu, ưu tiên câu về bước cấp này làm
    D.procs.forEach(function (p) {
      if (p.x) return;
      var mine = p.qs.filter(function (q) { return !q.x && q.aud.indexOf(a.code) >= 0; });
      if (mine.length) qs.push(shuffle(mine).slice(0, 4));
    });
    var out = [], round = 0;
    while (out.length < 20 && qs.some(function (l) { return l.length > round; })) {
      shuffle(qs).forEach(function (l) { if (l[round] && out.length < 20) out.push(l[round]); });
      round++;
    }
    return { title: 'Bài kiểm tra cuối – ' + a.ten, n: 20, qs: out };
  }

  function render() {
    var v = sel.value, P = pool(v);
    if (location.hash !== '#' + v) history.replaceState(null, '', '#' + v);
    cur = shuffle(P.qs).slice(0, P.n).map(function (q) {
      var idx = shuffle(q.o.map(function (o, k) { return k; }));
      return { q: q.q, o: idx.map(function (k) { return q.o[k]; }), a: idx.indexOf(q.a), why: q.why };
    });
    cur.title = P.title; checked = false;
    document.getElementById('qe-score').innerHTML = '';
    document.getElementById('qe-dl').style.display = 'none';
    document.getElementById('qe-list').innerHTML = '<h3>' + esc(P.title) + '</h3>' + cur.map(function (q, i) {
      return '<div class="qz" data-a="' + q.a + '"><p class="qz-q">Câu ' + (i + 1) + '. ' + esc(q.q) + '</p>' +
        q.o.map(function (o, k) { return '<label class="qz-o" data-k="' + k + '"><input type="radio" name="qe' + i + '" value="' + k + '"> ' + 'ABCD'[k] + '. ' + esc(o) + '</label>'; }).join('') +
        '<p class="qz-why"><b>Đáp án đúng: ' + 'ABCD'[q.a] + '. ' + esc(q.o[q.a]) + '</b><br>' + esc(q.why || '') + '</p></div>';
    }).join('');
  }

  function check() {
    var boxes = document.querySelectorAll('#qe-list .qz'), ok = 0, blank = 0;
    boxes.forEach(function (b, i) {
      var c = b.querySelector('input:checked');
      cur[i].pick = c ? +c.value : -1;
      if (!c) blank++;
    });
    if (blank && !checked && !confirm('Còn ' + blank + ' câu chưa trả lời. Vẫn chấm điểm?')) return;
    boxes.forEach(function (b, i) {
      var a = cur[i].a, good = cur[i].pick === a;
      b.classList.remove('ok', 'bad'); b.classList.add('done', good ? 'ok' : 'bad');
      if (good) ok++;
      var r = b.querySelector('.qz-o[data-k="' + a + '"]'); if (r) r.classList.add('right');
    });
    var pct = Math.round(ok / boxes.length * 100), pass = ok / boxes.length >= PASS;
    var who = { name: document.getElementById('qe-name').value.trim(), unit: document.getElementById('qe-unit').value.trim() };
    save('pos-quiz-me', who);
    document.getElementById('qe-score').innerHTML = '<div class="admonition ' + (pass ? 'success' : 'warning') + '"><p class="admonition-title">' +
      (pass ? 'Đạt' : 'Chưa đạt') + ': ' + ok + '/' + boxes.length + ' câu đúng (' + pct + '%)</p><p>' +
      (pass ? 'Bạn đã nắm được nội dung bài này.' : 'Cần đúng từ 80%. Xem lại các câu sai (giải thích bên dưới mỗi câu) rồi bấm "Làm bài mới".') + '</p></div>';
    document.getElementById('qe-dl').style.display = '';
    if (!checked) {
      var h = load(KEY, []);
      h.unshift({ t: new Date().toLocaleString('vi-VN'), bai: cur.title, diem: ok + '/' + boxes.length, pct: pct, dat: pass });
      save(KEY, h.slice(0, 30));
    }
    checked = true; hist();
    document.getElementById('qe-score').scrollIntoView({ behavior: 'smooth', block: 'center' });
  }

  function csv() {
    var who = { name: document.getElementById('qe-name').value.trim(), unit: document.getElementById('qe-unit').value.trim() };
    var ok = cur.filter(function (q) { return q.pick === q.a; }).length;
    var q = function (s) { return '"' + String(s == null ? '' : s).replace(/"/g, '""') + '"'; };
    var rows = [['Họ tên', who.name], ['Đơn vị', who.unit], ['Bài', cur.title], ['Thời gian', new Date().toLocaleString('vi-VN')],
      ['Điểm', ok + '/' + cur.length], ['Kết quả', ok / cur.length >= PASS ? 'Đạt' : 'Chưa đạt'], [],
      ['Câu', 'Nội dung', 'Đã chọn', 'Đáp án đúng', 'Đúng/Sai']];
    cur.forEach(function (x, i) {
      rows.push([i + 1, x.q, x.pick >= 0 ? 'ABCD'[x.pick] + '. ' + x.o[x.pick] : '(bỏ trống)', 'ABCD'[x.a] + '. ' + x.o[x.a], x.pick === x.a ? 'Đúng' : 'Sai']);
    });
    var blob = new Blob(['﻿' + rows.map(function (r) { return r.map(q).join(','); }).join('\r\n')], { type: 'text/csv;charset=utf-8' });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = ('ket-qua-quiz_' + (who.name || 'hoc-vien') + '_' + sel.value + '.csv').replace(/\s+/g, '-');
    document.body.appendChild(a); a.click(); a.remove();
  }

  function hist() {
    var h = load(KEY, []);
    document.getElementById('qe-hist').innerHTML = h.length ? '<h3>Lịch sử làm bài trên máy này</h3><table><tr><th>Thời gian</th><th>Bài</th><th>Điểm</th><th>Kết quả</th></tr>' +
      h.map(function (x) { return '<tr><td>' + esc(x.t) + '</td><td>' + esc(x.bai) + '</td><td>' + esc(x.diem) + ' (' + x.pct + '%)</td><td>' + (x.dat ? 'Đạt' : 'Chưa đạt') + '</td></tr>'; }).join('') +
      '</table>' : '';
  }

  function fromHash() {
    var h = location.hash.slice(1);
    if (h && sel.querySelector('option[value="' + h + '"]')) sel.value = h;
  }
  sel.onchange = render;
  document.getElementById('qe-new').onclick = render;
  document.getElementById('qe-check').onclick = check;
  document.getElementById('qe-dl').onclick = csv;
  window.addEventListener('hashchange', function () { fromHash(); render(); });
  fromHash(); render(); hist();
})();
