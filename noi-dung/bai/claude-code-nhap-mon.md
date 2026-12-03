---
tieu-de: Claude Code cho người không chuyên
tom-tat: Công cụ lập trình của Claude không chỉ dành cho lập trình viên. Biết nó là gì, khi nào đáng thử và bắt đầu từ đâu cho nhẹ nhàng.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["claude code", "lập trình", "code", "terminal", "dòng lệnh", "tự động hóa", "vs code", "CLAUDE.md"]
---

> [!success]
> - Hiểu Claude Code là gì và khác ứng dụng Claude ở đâu.
> - Biết cách bắt đầu dễ nhất mà không cần gõ lệnh.
> - Biết các thói quen an toàn tối thiểu.

## Claude Code là gì

**Claude Code** là công cụ lập trình kiểu tác nhân: nó đọc cả một thư mục mã nguồn, sửa nhiều tệp, chạy lệnh và kiểm tra kết quả. Bạn mô tả điều muốn làm bằng lời thường, Claude Code lên kế hoạch, viết mã và thử xem có chạy không.

Bạn ==không cần Claude Code để dùng Claude==. Mọi bài trước trong kho này đều không đòi hỏi nó. Nó đáng thử khi bạn muốn:

- Tự làm một trang web hay công cụ nhỏ hoàn chỉnh, lớn hơn mức một artifact.
- Tự động hóa việc lặp lại với tệp trên máy bằng các đoạn mã nhỏ.
- Học lập trình với một người hướng dẫn kiên nhẫn ngồi ngay trong dự án.

## Chạy ở đâu

```trung-tam
tieu-de: Cùng một bộ máy, nhiều cửa vào
tam: Claude Code
Claude Desktop | Thẻ Code trong ứng dụng, không cần cài thêm
Web | claude.ai/code, chạy trên đám mây
Điện thoại | Theo dõi và giao việc từ ứng dụng Claude
Terminal | Bản dòng lệnh đầy đủ tính năng
VS Code, JetBrains | Tiện ích trong trình soạn mã
Slack | Qua Claude Tag, gói Team và Enterprise
```

Phần lớn các cửa này cần gói trả phí. Claude Code dùng chung hạn mức với ứng dụng Claude.

## Bắt đầu dễ nhất

```luong
tieu-de: Lối vào cho người chưa từng gõ lệnh
Mở Claude Desktop | Đăng nhập bằng tài khoản trả phí
Bấm thẻ Code | Claude Code có sẵn trong ứng dụng
Chọn một thư mục thử | Thư mục mới, trống, không chứa gì quan trọng
```

Nếu muốn dùng bản dòng lệnh, trang tài liệu chính thức có lệnh cài cho từng hệ điều hành và một bài hướng dẫn mở terminal cho người mới. Hãy chép lệnh ==từ trang chính thức==, đừng chép từ nguồn khác.

```prompt
tieu-de: Việc đầu tiên nên giao cho Claude Code
khi-dung: Dùng trong một thư mục trống. Không cần biết lập trình.
---
Mình chưa biết lập trình. Hãy làm cho mình một trang web một trang để [theo dõi thói quen uống nước mỗi ngày]: có nút cộng một ly, hiện số ly hôm nay và biểu đồ 7 ngày gần nhất. Dữ liệu lưu ngay trên trình duyệt.

Trước khi viết mã, hãy giải thích kế hoạch bằng lời thường và chờ mình đồng ý.
Viết xong thì hướng dẫn mình cách mở trang để xem, từng bước một.
```

## Ba khái niệm sẽ gặp

- **CLAUDE.md**: một tệp ghi chú đặt trong thư mục dự án. Claude Code đọc nó ở đầu mỗi phiên, giống như chỉ dẫn của một Project.
- **Skills**: cũng là skills bạn đã học ở bài [[skills-va-plugins]], dùng chung giữa ứng dụng Claude và Claude Code.
- **Chạy theo lịch và chạy trên đám mây**: Claude Code cũng nhận việc định kỳ và việc dài, giống tác vụ theo lịch.

## Thói quen an toàn tối thiểu

> [!warning]
> - Làm trong một thư mục riêng cho dự án, đừng mở Claude Code ở thư mục chứa tài liệu cá nhân.
> - Đọc phần tóm tắt thay đổi trước khi chấp nhận. Chưa hiểu thì hỏi: *“Giải thích thay đổi này cho người không biết lập trình.”*
> - Khi quen hơn, học dùng git để lưu các mốc và quay lại được khi hỏng.
> - Không dán khóa bí mật, mật khẩu vào dự án.

Muốn học bài bản, Anthropic có khóa miễn phí Claude Code 101. Xem bài [[hoc-tiep]].

> [!todo]
> Nếu bạn dùng gói trả phí: mở thẻ Code trong Claude Desktop, tạo một thư mục trống và giao prompt ở trên. Mục tiêu chỉ là thấy một trang web do mình “đặt hàng” chạy được.

```trac-nghiem
? Người mới dùng Claude có bắt buộc phải học Claude Code không?
- Có, đó là bước đầu tiên
* Không, nó là công cụ thêm cho việc lập trình và tự động hóa
- Có, nếu muốn tải tệp lên
> Mọi tính năng cơ bản của Claude dùng được mà không cần Claude Code.
? Cách bắt đầu Claude Code nhẹ nhàng nhất cho người chưa gõ lệnh là gì?
* Mở thẻ Code trong Claude Desktop
- Tự biên dịch từ mã nguồn
- Cài một hệ điều hành mới
> Ứng dụng Claude Desktop đã kèm Claude Code, không cần cài bản dòng lệnh riêng.
```

## Nguồn tham khảo

- [Claude Code overview](https://code.claude.com/docs/en/overview), tài liệu chính thức của Claude Code
- [Terminal guide](https://code.claude.com/docs/en/terminal-guide), hướng dẫn mở terminal cho người mới
- [Claude Academy](https://academy.claude.com/), các khóa học miễn phí
