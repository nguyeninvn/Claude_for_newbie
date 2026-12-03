# Thư mục “kèm theo”

Mọi tệp đặt trong thư mục này được công cụ dựng chép nguyên vẹn vào gốc website (thư mục `site/`), giữ nguyên tên và thư mục con. Riêng tệp `DOC-TOI.md` này thì không chép.

Dùng cho những tệp mà hosting cần nhưng không thuộc nội dung bài học:

| Tệp | Dùng khi |
|---|---|
| `.htaccess` | Hosting Apache (cPanel, DirectAdmin). Chép nội dung từ `trien-khai/htaccess-mau.txt` rồi sửa cho hợp |
| `CNAME` | GitHub Pages kiểu “Deploy from a branch” với tên miền riêng |
| `_headers` | Cloudflare Pages, Netlify |
| Tệp xác minh tên miền | Google Search Console và các dịch vụ tương tự yêu cầu đặt một tệp ở gốc website |

Lưu ý:

- Không đặt ở đây tệp trùng tên với tệp do công cụ dựng tạo ra (ví dụ `index.html`, `feed.xml`). Công cụ sẽ báo lỗi.
- Không đặt mật khẩu, khóa truy cập hay dữ liệu cá nhân. Mọi thứ trong thư mục này sẽ nằm công khai trên website.
