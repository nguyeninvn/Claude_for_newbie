# Claude Toàn Thư

Kho tư liệu tự học Claude bằng tiếng Việt cho người mới bắt đầu, trình bày như một quyển sách dạng website: có lộ trình, bài ngắn, sơ đồ, hội thoại mẫu, bài tập, trắc nghiệm, thư viện prompt, từ điển thuật ngữ và trang “Có gì mới”.

Lúc ra mắt (02/12/2026) kho có 56 bài trong 8 phần, 25 bản tin cập nhật, 56 thuật ngữ và 75 prompt mẫu. Mọi dữ kiện được đối chiếu với nguồn chính thức của Anthropic tới ngày đó.

> Đây là tư liệu học tập độc lập, không do Anthropic biên soạn hay bảo trợ.

## Kho gốc

Bản gốc của kho nằm trên GitHub: `nguyeninvn/Claude_for_newbie`, nhánh `main`. Mỗi sáng Claude quét nguồn chính thức, soát lại một phần nội dung cũ và gửi thay đổi qua một pull request. Khi pull request được gộp, GitHub tự dựng lại website và đẩy lên hosting. Chi tiết và những việc còn lại nằm ở mục 0 của `HUONG-DAN-VAN-HANH.md`.

## Xem website

Thư mục `site/` không nằm trong kho GitHub. Trên máy, chạy công cụ dựng một lần (xem bên dưới) rồi mở tệp `site/index.html` bằng trình duyệt. Website chạy được ngay từ ổ đĩa, không cần mạng và không cần máy chủ.

## Thư mục nào làm gì

| Thư mục, tệp | Vai trò | Ai sửa |
|---|---|---|
| `noi-dung/bai/` | 56 bài học, mỗi bài một tệp Markdown | Người soạn, Claude |
| `noi-dung/cap-nhat/` | Bản tin “Có gì mới”, mỗi tin một tệp có ngày | Claude (theo lịch), người soạn |
| `noi-dung/muc-luc.json` | Xương sống của kho: các phần, thứ tự bài, lộ trình gợi ý | Người quản trị |
| `noi-dung/du-kien.json` | Mọi con số hay thay đổi (giá, giới hạn, tên mô hình), kèm ngày và nguồn | Claude (theo lịch) |
| `noi-dung/thuat-ngu.md` | Từ điển thuật ngữ | Người soạn, Claude |
| `noi-dung/cau-hinh.json` | Tên kho, địa chỉ website, kênh theo dõi, cách phát hành | Người quản trị |
| `giao-dien/` | Khuôn trang, CSS, JavaScript, phông chữ, hình minh họa | Ít khi cần sửa |
| `cong-cu/dung.py` | Công cụ kiểm tra nội dung và dựng website | Ít khi cần sửa |
| `cong-cu/QUY-TRINH-CAP-NHAT.md` | Quy trình cập nhật mà Claude làm theo ở mỗi lượt chạy | Người quản trị |
| `cong-cu/SO-TAY-BIEN-SOAN.md` | Cách viết bài và dùng các thành phần minh họa | Đọc khi soạn bài |
| `trien-khai/` | Mẫu cấu hình để đưa website lên hosting | Dùng khi đưa lên mạng |
| `.github/workflows/` | Việc GitHub tự làm: kiểm tra pull request, dựng và đẩy website lên hosting | Người quản trị |
| `CLAUDE.md` | Chỉ dẫn ngắn cho Claude khi làm việc trong kho | Người quản trị |
| `site/` | Website đã dựng. Không sửa tay ở đây, mỗi lần dựng sẽ ghi đè | Công cụ dựng |

## Sửa nội dung rồi dựng lại

1. Sửa hoặc thêm tệp trong `noi-dung/` (mở bằng Obsidian hay trình soạn thảo nào cũng được).
2. Chạy công cụ dựng tại thư mục gốc của kho:

   ```
   python3 cong-cu/dung.py
   ```

   Trên Windows, lệnh thường là `python cong-cu\dung.py` hoặc `py cong-cu\dung.py`. Cần Python 3.8 trở lên, không cần cài thêm gói nào.
3. Đọc kết quả:
   - `Đã dựng xong…`: website trong `site/` đã mới.
   - `LỖI: …`: nội dung sai cấu trúc (liên kết tới bài không tồn tại, thiếu nguồn, bài chưa có trong mục lục…). Công cụ không ghi gì ra website cho tới khi sửa xong.
   - `CẢNH BÁO: …`: vẫn dựng, nhưng nên xử lý (ví dụ dữ kiện đã quá hạn kiểm chứng).

Chỉ muốn kiểm tra mà không ghi tệp: `python3 cong-cu/dung.py --kiem-tra`.

Không có Python trên máy cũng không sao: mở thư mục này trong Claude và nhờ “dựng lại kho”.

## Dùng với Obsidian

- Các bài trong `noi-dung/bai/` là ghi chú Markdown thường. Liên kết `[[ten-bai]]` giữa các bài hoạt động ngay trong Obsidian.
- Các khối như ```` ```luong ````, ```` ```hoi-thoai ````, ```` ```trac-nghiem ```` hiện trong Obsidian như khối mã. Trên website chúng thành sơ đồ, hội thoại mẫu, câu hỏi.
- Tên tệp bài học khá ngắn (ví dụ `projects.md`, `artifacts.md`, `tri-nho.md`). Nếu vault đã có ghi chú trùng tên ở thư mục khác, Obsidian vẫn phân biệt theo đường dẫn, nhưng khi gõ liên kết hãy chọn đúng tệp trong danh sách gợi ý.
- Đừng đổi tên tệp bài học khi chưa cần. Nếu đổi, phải sửa cả id trong `noi-dung/muc-luc.json`. Quên thì công cụ dựng sẽ báo lỗi và chỉ đúng chỗ.

## Trước khi đưa lên mạng

Mở `noi-dung/cau-hinh.json` và điền:

- `url-goc`: địa chỉ website sau khi có hosting, ví dụ `https://hoc-claude.example.vn`. Nguồn tin RSS, sơ đồ trang và trang báo lỗi 404 cần địa chỉ này.
- `kenh-theo-doi`: các kênh nhận thông báo (nhóm Zalo, kênh Telegram, trang đăng ký email…). Mỗi kênh là `{"ten": "...", "url": "https://...", "mo-ta": "..."}`. Chúng hiện ở đầu trang “Có gì mới”.

Sau đó đọc `HUONG-DAN-VAN-HANH.md`: cách giao cho Claude cập nhật theo lịch, các cách đưa lên hosting, và cách báo cho người học.

## Ghi công

- Phông chữ Be Vietnam Pro và Playpen Sans, giấy phép SIL Open Font License 1.1 (bản giấy phép nằm trong `giao-dien/phong-chu/`).
- Dữ kiện lấy từ trung tâm trợ giúp, tài liệu, blog và trang tin của Anthropic. Đường dẫn nguồn nằm ở cuối từng bài.
- Claude là sản phẩm và nhãn hiệu của Anthropic.
- Tệp `giao-dien/favicon.svg` có kèm một khối siêu dữ liệu nguồn gốc (content credentials, chuẩn C2PA) do hệ thống của Claude tự gắn vào tệp ảnh khi giao tệp. Khối này không ảnh hưởng tới cách biểu tượng hiển thị.
