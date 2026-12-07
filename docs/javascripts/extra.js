(function () {
  // Đánh số bước (giữ đúng số khi danh sách bị ngắt bởi bảng: dùng thuộc tính start)
  function numberSteps(root) {
    root.querySelectorAll('.md-typeset ol').forEach(function (ol) {
      var n = parseInt(ol.getAttribute('start') || '1', 10);
      Array.prototype.forEach.call(ol.children, function (li) {
        if (li.tagName === 'LI') li.setAttribute('data-step', n++);
      });
    });
  }

  // Ảnh: thêm chú thích từ alt; ảnh chưa có thì hiện khung "đang cập nhật"
  function missing(img) {
    if (img.dataset.missing) return;
    img.dataset.missing = '1';
    var box = document.createElement('div');
    box.className = 'img-missing';
    box.textContent = 'Ảnh minh họa đang cập nhật' + (img.alt ? ': ' + img.alt : '');
    var host = img.closest('a.glightbox') || img;
    var cap = host.nextElementSibling;
    if (cap && cap.classList.contains('img-cap')) cap.remove();
    host.replaceWith(box);
  }
  function setupImages(root) {
    root.querySelectorAll('.md-content img').forEach(function (img) {
      if (img.closest('.hero') || img.classList.contains('twemoji') || img.dataset.done) return;
      img.dataset.done = '1';
      var host = img.closest('a.glightbox') || img;
      if (img.alt && !(host.nextElementSibling && host.nextElementSibling.classList.contains('img-cap'))) {
        var cap = document.createElement('span');
        cap.className = 'img-cap';
        cap.textContent = img.alt;
        host.after(cap);
      }
      if (img.complete && img.naturalWidth === 0) missing(img);
      else img.addEventListener('error', function () { missing(img); });
    });
  }

  // Bài kiểm tra
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function quiz() {
    var app = document.getElementById('quiz-app');
    if (!app || !window.QUIZ) return;
    var opts = '<option value="mix">Ngẫu nhiên tổng hợp (20 câu)</option>' +
      window.QUIZ.map(function (m, i) { return '<option value="' + i + '">' + esc(m.ph) + ' (' + m.qs.length + ' câu)</option>'; }).join('');
    app.innerHTML = '<div class="qz-bar"><label>Phân hệ: <select id="qz-sel">' + opts + '</select></label>' +
      '<button class="md-button" id="qz-new">Làm bài mới</button></div><div id="qz-list"></div>' +
      '<p><button class="md-button md-button--primary" id="qz-check">Chấm điểm</button> <span class="qz-score" id="qz-score"></span></p>';
    function render() {
      var v = document.getElementById('qz-sel').value, qs;
      if (v === 'mix') { qs = []; window.QUIZ.forEach(function (m) { m.qs.forEach(function (q) { qs.push(q); }); }); qs = shuffle(qs).slice(0, 20); }
      else qs = window.QUIZ[+v].qs.slice();
      document.getElementById('qz-score').textContent = '';
      document.getElementById('qz-list').innerHTML = qs.map(function (q, i) {
        // đảo thứ tự phương án để đáp án không dồn về một chữ cái
        var idx = shuffle(q.o.map(function (o, k) { return k; }).filter(function (k) { return q.o[k]; }));
        var a = idx.indexOf(q.a);
        return '<div class="qz" data-a="' + a + '"><p class="qz-q">Câu ' + (i + 1) + '. ' + esc(q.q) + '</p>' +
          idx.map(function (orig, k) { return '<label class="qz-o" data-k="' + k + '"><input type="radio" name="q' + i + '" value="' + k + '"> ' + 'ABCD'[k] + '. ' + esc(q.o[orig]) + '</label>'; }).join('') +
          '<p class="qz-why"><b>Đáp án đúng: ' + 'ABCD'[a] + '. ' + esc(q.o[q.a]) + '</b><br>' + esc(q.why || '') + '</p></div>';
      }).join('');
    }
    document.getElementById('qz-sel').onchange = render;
    document.getElementById('qz-new').onclick = render;
    document.getElementById('qz-check').onclick = function () {
      var boxes = document.querySelectorAll('#qz-list .qz'), ok = 0;
      boxes.forEach(function (b) {
        var a = +b.dataset.a, c = b.querySelector('input:checked');
        b.classList.remove('ok', 'bad'); b.classList.add('done', c && +c.value === a ? 'ok' : 'bad');
        if (c && +c.value === a) ok++;
        var r = b.querySelector('.qz-o[data-k="' + a + '"]'); if (r) r.classList.add('right');
      });
      document.getElementById('qz-score').textContent = 'Kết quả: ' + ok + '/' + boxes.length + ' câu đúng';
    };
    render();
  }

  function init() { numberSteps(document); setupImages(document); quiz(); }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(init);
  else document.addEventListener('DOMContentLoaded', init);
})();
