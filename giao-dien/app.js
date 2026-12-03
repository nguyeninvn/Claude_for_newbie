/* Claude Toàn Thư: toàn bộ tương tác. Không gọi mạng ngoài, không eval.
   Dữ liệu chữ đưa vào trang bằng textContent; riêng kết quả "cây quyết định" là HTML do công cụ dựng sinh ra. */
(function () {
  'use strict';
  var D = document, H = D.documentElement, GOC = H.getAttribute('data-goc') || '';
  var KHO = window.__KHO || { cn: [], bai: [] };
  var GIAM = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, r) { return (r || D).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); }
  function doc(k, mac) { try { var v = localStorage.getItem(k); return v === null ? mac : JSON.parse(v); } catch (e) { return mac; } }
  function luu(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* bỏ qua */ } }
  function boDau(s) { return (s || '').toLowerCase().replace(/đ/g, 'd').normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function tao(the, lop, chu) { var el = D.createElement(the); if (lop) el.className = lop; if (chu != null) el.textContent = chu; return el; }

  /* ---- nền sáng / tối ---- */
  var nutGd = $('[data-doi-giao-dien]');
  if (nutGd) nutGd.addEventListener('click', function () {
    var toi = H.classList.toggle('toi');
    try { localStorage.setItem('ctt:giao-dien', toi ? 'toi' : 'sang'); } catch (e) { /* bỏ qua */ }
  });

  /* ---- mục lục dạng ngăn kéo ---- */
  var ml = $('#muc-luc'), che = $('[data-man-che]'), nutMl = $('[data-mo-ml]');
  function moMl(mo) {
    if (!ml) return;
    ml.classList.toggle('mo', mo);
    if (che) che.hidden = !mo;
    if (nutMl) nutMl.setAttribute('aria-expanded', mo ? 'true' : 'false');
    if (mo) { var a = $('a[aria-current]', ml) || $('a', ml); if (a) a.focus(); } else if (nutMl) nutMl.focus();
  }

  /* ---- tiến độ học ---- */
  var HOC = doc('ctt:hoc', {});
  if (!HOC || typeof HOC !== 'object') HOC = {};
  function veTienDo() {
    $$('a[data-bai]').forEach(function (a) { a.classList.toggle('da-hoc', !!HOC[a.getAttribute('data-bai')]); });
    var tong = KHO.bai.length, xong = 0, phan = {}, tiep = null;
    KHO.bai.forEach(function (b) {
      var x = !!HOC[b.id];
      if (x) xong++; else if (!tiep) tiep = b;
      (phan[b.p] = phan[b.p] || []).push(x);
    });
    $$('[data-phan]').forEach(function (el) {
      var ds = phan[el.getAttribute('data-phan')] || [];
      el.classList.toggle('xong', ds.length > 0 && ds.every(Boolean));
    });
    $$('[data-tien-do]').forEach(function (el) {
      el.hidden = !xong;
      el.textContent = 'Bạn đã học ' + xong + '/' + tong + ' bài' + (xong === tong ? '. Hoàn thành cả lộ trình!' : '.');
    });
    $$('[data-hoc-tiep]').forEach(function (a) {
      if (xong && tiep) { a.textContent = 'Học tiếp: ' + tiep.t; a.setAttribute('href', GOC + 'bai/' + tiep.id + '.html'); }
    });
    $$('[data-da-hoc]').forEach(function (b) {
      var x = !!HOC[b.getAttribute('data-da-hoc')];
      b.classList.toggle('xong', x);
      b.textContent = x ? 'Đã học xong (bấm để bỏ đánh dấu)' : 'Đánh dấu đã học xong';
      b.setAttribute('aria-pressed', x ? 'true' : 'false');
    });
  }
  veTienDo();

  /* ---- nhãn "Mới" cho bài vừa cập nhật ---- */
  var soNgay = parseInt(H.getAttribute('data-so-ngay-moi'), 10) || 14;
  $$('a[data-cn]').forEach(function (a) {
    var n = a.getAttribute('data-cn');
    if (!n) return;
    var kc = (Date.now() - new Date(n + 'T00:00:00').getTime()) / 864e5;
    if (kc >= 0 && kc <= soNgay) a.appendChild(tao('span', 'the the-moi', 'Vừa cập nhật'));
  });

  /* ---- bản tin chưa đọc ---- */
  var daXem = doc('ctt:cn-xem', null), tatCa = KHO.cn.map(function (u) { return u.id; });
  var chuaXem = Array.isArray(daXem) ? tatCa.filter(function (id) { return daXem.indexOf(id) < 0; }) : [];
  if (!Array.isArray(daXem)) luu('ctt:cn-xem', tatCa);
  if (chuaXem.length) {
    $$('[data-cn-link]').forEach(function (a) {
      var s = tao('span', 'cn-so', String(chuaXem.length));
      s.setAttribute('aria-label', chuaXem.length + ' bản tin mới');
      a.appendChild(s);
    });
    $$('[data-cn-id]').forEach(function (li) {
      if (chuaXem.indexOf(li.getAttribute('data-cn-id')) > -1) {
        li.classList.add('la-moi');
        var dau = $('.cn-dau', li) || li;
        dau.appendChild(tao('span', 'the the-moi', 'Mới'));
      }
    });
  }
  if (D.body.classList.contains('trang-cap-nhat')) luu('ctt:cn-xem', tatCa);

  /* ---- chép vào bộ nhớ tạm ---- */
  function chep(chu, nut) {
    function xong() {
      var cu = nut.getAttribute('data-nhan') || nut.textContent;
      nut.setAttribute('data-nhan', cu);
      nut.textContent = 'Đã chép';
      nut.classList.add('da-chep');
      setTimeout(function () { nut.textContent = cu; nut.classList.remove('da-chep'); }, 1600);
    }
    function duPhong() {
      var t = tao('textarea', 'bo-qua');
      t.value = chu; t.setAttribute('readonly', '');
      D.body.appendChild(t); t.select();
      try { D.execCommand('copy'); xong(); } catch (e) { /* bỏ qua */ }
      D.body.removeChild(t);
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(chu).then(xong, duPhong); else duPhong();
  }

  /* ---- sơ đồ luồng: tô lần lượt từng bước ---- */
  function chayLuong(fig) {
    var ds = $$('.buoc', fig);
    if (GIAM || ds.length < 2 || fig._chay) return;
    fig._chay = true;
    var i = 0, vong = 0;
    var t = setInterval(function () {
      ds.forEach(function (b, k) { b.classList.toggle('dang', k === i); });
      i++;
      if (i > ds.length) { i = 0; vong++; if (vong >= 2) { clearInterval(t); fig._chay = false; } }
    }, 1150);
  }

  /* ---- hội thoại mẫu: hiện từng tin ---- */
  function chayHoiThoai(fig) {
    var ds = $$('.tin', fig), nut = $('[data-xem-lai]', fig), i = 0;
    if (GIAM) { fig.classList.add('xong'); return; }
    fig.classList.remove('xong');
    ds.forEach(function (t) { t.classList.remove('hien', 'go'); });
    (function tiep() {
      if (i >= ds.length) { fig.classList.add('xong'); if (nut) nut.hidden = false; return; }
      var t = ds[i++];
      t.classList.add('hien');
      if (t.classList.contains('tin-claude')) {
        t.classList.add('go');
        setTimeout(function () { t.classList.remove('go'); setTimeout(tiep, 750); }, 950);
      } else setTimeout(tiep, 850);
    })();
  }

  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target;
      el.classList.add('thay');
      if (el.hasAttribute('data-luong')) chayLuong(el);
      if (el.hasAttribute('data-hoi-thoai')) chayHoiThoai(el);
      io.unobserve(el);
    });
  }, { threshold: 0.3 }) : null;
  $$('[data-dong],[data-hoi-thoai]').forEach(function (el) {
    if (io) io.observe(el); else el.classList.add('thay', 'xong');
  });

  /* ---- cây quyết định ---- */
  $$('[data-cay]').forEach(function (el) {
    var d, than = $('.cay-than', el), vet = [];
    try { d = JSON.parse(el.getAttribute('data-cay')); } catch (e) { return; }
    function nutBam(chu, lam) { var b = tao('button', 'nut nut-nho', chu); b.type = 'button'; b.addEventListener('click', lam); return b; }
    function ve(id) {
      var n = d.nut[id];
      than.textContent = '';
      if (vet.length) than.appendChild(tao('p', 'cay-vet', 'Bạn đã chọn: ' + vet.join(', ')));
      if (n.ket) {
        var k = tao('div', 'cay-ket');
        k.innerHTML = n.ket; /* HTML tin cậy, do công cụ dựng tạo từ nội dung của kho */
        than.appendChild(k);
        than.appendChild(nutBam('Chọn lại từ đầu', function () { vet = []; ve(d['bat-dau']); }));
        return;
      }
      than.appendChild(tao('p', 'cay-hoi', n.hoi));
      var c = tao('div', 'cay-chon');
      n.chon.forEach(function (x) { c.appendChild(nutBam(x[0], function () { vet.push(x[0]); ve(x[1]); })); });
      than.appendChild(c);
    }
    ve(d['bat-dau']);
  });

  /* ---- xưởng ráp prompt ---- */
  $$('[data-dung-prompt]').forEach(function (el) {
    var o = $$('[data-dp]', el), ra = $('[data-dp-ra]', el), trong = ra.textContent;
    var NHAN = { vai: '', bc: 'Bối cảnh: ', nv: 'Việc cần làm: ', dd: 'Định dạng mong muốn: ', vd: 'Ví dụ và lưu ý: ' };
    var MAU = {
      vai: 'Bạn là nhân viên chăm sóc khách hàng nhiều kinh nghiệm của một cửa hàng nội thất.',
      bc: 'Khách đặt bàn làm việc ngày 20/11, hẹn giao 25/11 nhưng hàng về trễ một tuần do xưởng. Khách đã nhắn hỏi hai lần và đang khá bực.',
      nv: 'Viết email xin lỗi khách, giải thích ngắn gọn lý do, báo ngày giao mới là 02/12 và tặng mã giảm 10% cho đơn sau.',
      dd: 'Email dưới 150 chữ, có dòng tiêu đề, giọng chân thành, không sáo rỗng.',
      vd: 'Xưng "em", gọi khách là "anh Minh". Tránh câu chung chung kiểu "chúng tôi rất tiếc vì sự bất tiện này".'
    };
    function ve() {
      var p = [];
      o.forEach(function (t) { var v = t.value.trim(); if (v) p.push((NHAN[t.getAttribute('data-dp')] || '') + v); });
      ra.textContent = p.length ? p.join('\n\n') : trong;
    }
    o.forEach(function (t) { t.addEventListener('input', ve); });
    $('[data-dp-mau]', el).addEventListener('click', function () { o.forEach(function (t) { t.value = MAU[t.getAttribute('data-dp')] || ''; }); ve(); });
    $('[data-dp-xoa]', el).addEventListener('click', function () { o.forEach(function (t) { t.value = ''; }); ve(); });
  });

  /* ---- mặt bàn ngữ cảnh ---- */
  $$('[data-ngu-canh]').forEach(function (el) {
    var ban = $('[data-nc-ban]', el), so = $('[data-nc-so]', el), ds = $('[data-nc-ds]', el), co = 200000, vat = [];
    function ve() {
      var tong = 0;
      ban.textContent = ''; ds.textContent = '';
      vat.forEach(function (x, i) {
        tong += x.t;
        var m = tao('span', 'nc-manh k' + (i % 4));
        ban.appendChild(m);
        m.style.flexBasis = Math.min(100, x.t / co * 100) + '%';
        ds.appendChild(tao('li', '', (i + 1) + '. ' + x.n + ': khoảng ' + x.t.toLocaleString('vi-VN') + ' token'));
      });
      var day = tong > co;
      el.classList.toggle('nc-day', day);
      so.textContent = '';
      if (!vat.length) { so.textContent = 'Mặt bàn đang trống. Bấm các nút ở trên để đặt đồ lên.'; return; }
      so.appendChild(D.createTextNode('Đã dùng khoảng ' + tong.toLocaleString('vi-VN') + ' / ' + co.toLocaleString('vi-VN') + ' token. '));
      if (day) so.appendChild(tao('span', 'nc-loi', 'Đầy bàn rồi: Claude phải tóm tắt hoặc bỏ bớt phần cũ, nên dễ quên chi tiết ở đầu. Hãy mở cuộc trò chuyện mới.'));
    }
    el.addEventListener('click', function (ev) {
      var b = ev.target.closest('button');
      if (!b) return;
      if (b.hasAttribute("data-nc")) vat.push({ t: parseInt(b.getAttribute('data-nc'), 10), n: b.getAttribute('data-nc-ten') });
      else if (b.hasAttribute("data-nc-xoa")) vat = [];
      else if (b.hasAttribute('data-nc-co')) {
        co = parseInt(b.getAttribute('data-nc-co'), 10);
        $$('[data-nc-co]', el).forEach(function (x) { x.classList.toggle('chon', x === b); });
      } else return;
      ve();
    });
    ve();
  });

  /* ---- tìm kiếm ---- */
  var tim = $('#tim'), oTim = $('#tim-o'), kq = $('[data-tim-kq]'), goi = $('[data-tim-goi]'), daNap = false, truoc = null;
  function trich(x, q) {
    if (x.m) return x.m;
    var i = boDau(x.x).indexOf(q);
    return i < 0 ? '' : (i > 50 ? '… ' : '') + x.x.substr(Math.max(0, i - 50), 150) + ' …';
  }
  function loc() {
    var q = boDau(oTim.value.trim()), tu = q.split(/\s+/), ds = [];
    kq.textContent = '';
    if (q.length < 2) { goi.textContent = 'Gõ ít nhất 2 ký tự. Không cần gõ dấu.'; return; }
    if (!window.__TIM) { goi.textContent = 'Đang nạp dữ liệu tìm kiếm…'; return; }
    window.__TIM.forEach(function (x) {
      if (x._t === undefined) { x._t = boDau(x.t); x._k = boDau(x.k + ' ' + x.m); x._x = boDau(x.x); }
      var d = 0;
      for (var i = 0; i < tu.length; i++) {
        var s = (x._t.indexOf(tu[i]) > -1 ? 6 : 0) + (x._k.indexOf(tu[i]) > -1 ? 3 : 0) + (x._x.indexOf(tu[i]) > -1 ? 1 : 0);
        if (!s) return;
        d += s;
      }
      if (x._t.indexOf(q) > -1) d += 8;
      ds.push([d, x]);
    });
    ds.sort(function (a, b) { return b[0] - a[0]; });
    goi.textContent = ds.length ? 'Tìm thấy ' + ds.length + ' kết quả' + (ds.length > 12 ? ', đang hiện 12 kết quả khớp nhất.' : '.') : 'Không thấy kết quả. Thử từ ngắn hơn hoặc từ đồng nghĩa.';
    ds.slice(0, 12).forEach(function (r) {
      var x = r[1], li = tao('li'), a = tao('a');
      a.href = GOC + x.u;
      a.appendChild(tao('span', 'kq-loai', x.l));
      a.appendChild(tao('span', 'kq-ten', x.t));
      a.appendChild(tao('span', 'kq-ta', trich(x, tu[0])));
      li.appendChild(a); kq.appendChild(li);
    });
  }
  function moTim() {
    if (!tim) return;
    truoc = D.activeElement;
    tim.hidden = false;
    oTim.focus(); oTim.select();
    if (!daNap) {
      daNap = true;
      var s = D.createElement('script');
      s.src = GOC + 'assets/du-lieu-tim-kiem.js?v=' + (KHO.v || '');
      s.onload = loc;
      s.onerror = function () { goi.textContent = 'Không nạp được dữ liệu tìm kiếm. Hãy tải lại trang.'; };
      D.head.appendChild(s);
    }
  }
  function dongTim() { if (tim && !tim.hidden) { tim.hidden = true; if (truoc && truoc.focus) truoc.focus(); } }
  if (oTim) oTim.addEventListener('input', loc);
  if (tim) tim.addEventListener('click', function (ev) { if (ev.target === tim) dongTim(); });

  /* ---- lọc trong trang ---- */
  $$('[data-loc-muc]').forEach(function (o) {
    o.addEventListener('input', function () {
      var q = boDau(o.value.trim()), co = 0;
      $$('[data-muc]').forEach(function (m) { var hien = !q || m.getAttribute('data-muc').indexOf(q) > -1; m.hidden = !hien; if (hien) co++; });
      $$('.pr-phan').forEach(function (p) { p.hidden = !$$('[data-muc]', p).some(function (m) { return !m.hidden; }); });
      var tr = $('[data-trong]'); if (tr) tr.hidden = co > 0;
    });
  });
  $$('[data-loc-cn]').forEach(function (khung) {
    khung.addEventListener('click', function (ev) {
      var b = ev.target.closest('.loc-nut');
      if (!b) return;
      var loai = b.getAttribute('data-loai');
      $$('.loc-nut', khung).forEach(function (x) { x.classList.toggle('chon', x === b); });
      $$('.cn').forEach(function (c) { c.hidden = !!loai && c.getAttribute('data-loai') !== loai; });
      $$('.cn-ds').forEach(function (ol) {
        var trong = !$$('.cn', ol).some(function (c) { return !c.hidden; });
        ol.hidden = trong;
        if (ol.previousElementSibling) ol.previousElementSibling.hidden = trong;
      });
    });
  });

  /* ---- bấm chung ---- */
  D.addEventListener('click', function (ev) {
    var t = ev.target, b;
    if (!t.closest) return;
    if ((b = t.closest('[data-chep]'))) {
      var khung = b.closest('.bang-den'), pre = khung && $('.bd-chu', khung);
      if (pre) chep(pre.textContent, b);
    } else if ((b = t.closest('[data-da-hoc]'))) {
      var id = b.getAttribute('data-da-hoc');
      if (HOC[id]) delete HOC[id]; else HOC[id] = new Date().toISOString().slice(0, 10);
      luu('ctt:hoc', HOC); veTienDo();
    } else if ((b = t.closest('[data-xoa-tien-do]'))) {
      if (b.getAttribute('data-chac') === '1') { HOC = {}; luu('ctt:hoc', HOC); veTienDo(); b.textContent = 'Đã xóa tiến độ'; b.removeAttribute('data-chac'); }
      else { b.setAttribute('data-chac', '1'); b.textContent = 'Bấm lần nữa để xóa hẳn'; setTimeout(function () { if (b.getAttribute('data-chac')) { b.removeAttribute('data-chac'); b.textContent = 'Xóa tiến độ học đã lưu'; } }, 5000); }
    } else if ((b = t.closest('[data-xem-lai]'))) {
      chayHoiThoai(b.closest('[data-hoi-thoai]'));
    } else if ((b = t.closest('.lua'))) {
      if (b.disabled) return;
      var cau = b.closest('[data-cau]'), dung = b.getAttribute('data-d') === '1';
      $$('.lua', cau).forEach(function (x) { x.disabled = true; if (x.getAttribute('data-d') === '1') x.classList.add('dung'); });
      if (!dung) b.classList.add('sai');
      cau.setAttribute('data-kq', dung ? '1' : '0');
      var g = $('.cau-giai', cau);
      if (g) { g.hidden = false; g.insertBefore(D.createTextNode(dung ? 'Đúng rồi. ' : 'Chưa đúng. '), g.firstChild); }
      var tn = cau.closest('[data-trac-nghiem]'), tat = $$('[data-cau]', tn);
      var lam = tat.filter(function (c) { return c.hasAttribute('data-kq'); });
      if (lam.length === tat.length) {
        var d = lam.filter(function (c) { return c.getAttribute('data-kq') === '1'; }).length, k = $('[data-tn-ket]', tn);
        k.hidden = false;
        k.textContent = 'Bạn đúng ' + d + '/' + tat.length + ' câu.' + (d === tat.length ? ' Nắm chắc bài rồi đấy!' : ' Đọc lại lời giải thích, rồi tải lại trang để thử lần nữa.');
      }
    } else if (t.closest('[data-mo-tim]')) moTim();
    else if (t.closest('[data-dong-tim]')) dongTim();
    else if (t.closest('[data-mo-ml]')) moMl(!ml.classList.contains('mo'));
    else if (t.closest('[data-dong-ml]') || t.closest('[data-man-che]')) moMl(false);
    else if ((b = t.closest('[data-luong]'))) chayLuong(b);
  });
  D.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') { if (tim && !tim.hidden) dongTim(); else if (ml && ml.classList.contains('mo')) moMl(false); }
    else if (ev.key === '/' && !ev.ctrlKey && !ev.metaKey && !/^(INPUT|TEXTAREA|SELECT)$/.test((ev.target.tagName || ''))) { ev.preventDefault(); moTim(); }
  });
})();
