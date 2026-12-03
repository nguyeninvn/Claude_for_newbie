/* Chạy sớm trong <head>: bật lớp "js" và áp nền sáng/tối trước khi vẽ trang. */
(function () {
  var d = document.documentElement;
  d.classList.add('js');
  try {
    var g = localStorage.getItem('ctt:giao-dien');
    if (g === 'toi' || (!g && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches)) d.classList.add('toi');
  } catch (e) { /* không có bộ nhớ trình duyệt thì dùng nền sáng */ }
})();
