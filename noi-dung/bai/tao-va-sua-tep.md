---
tieu-de: Nhờ Claude tạo tệp Word, Excel, PowerPoint, PDF
tom-tat: Claude viết và chạy mã trong một môi trường riêng để tạo ra tệp thật, tải về là dùng. Bạn không cần biết lập trình.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["tạo tệp", "excel", "word", "powerpoint", "pdf", "chạy mã", "code execution", "phân tích dữ liệu", "tải về"]
---

> [!success]
> - Biết Claude tạo và sửa được những loại tệp nào.
> - Biết bật tính năng ở đâu và tải tệp về thế nào.
> - Phân biệt khi nào dùng tệp, khi nào dùng artifact.

## Chuyện gì diễn ra phía sau

Khi bạn nhờ làm một tệp Excel, Claude viết một đoạn mã, chạy nó trong một môi trường cách ly gọi là **sandbox**, rồi trả tệp kết quả vào cuộc trò chuyện. Bạn chỉ thấy tệp để tải về.

```luong
tieu-de: Từ lời nhờ tới tệp tải về
Bạn mô tả tệp cần có | Loại tệp, nội dung, cách trình bày
Claude viết và chạy mã | Trong môi trường cách ly
Tệp hiện trong cuộc trò chuyện | Tải về, hoặc lưu vào Google Drive
```

Tính năng này có ở mọi gói và thường được bật sẵn. Muốn kiểm tra: vào **Settings**, phần **Capabilities**, tìm mục **Create and edit files** (bản cũ ghi là “Code execution and file creation”).

## Claude làm được những tệp nào

| Loại tệp | Ví dụ việc nên nhờ |
|---|---|
| **Excel (.xlsx)** | Bảng ngân sách có công thức, bảng theo dõi công việc |
| **Word (.docx)** | Báo cáo, đơn từ, hợp đồng mẫu |
| **PowerPoint (.pptx)** | Bộ slide từ dàn ý |
| **PDF** | Bản in đẹp của một tài liệu |
| **Ảnh biểu đồ (PNG)** | Biểu đồ vẽ từ số liệu bạn đưa |
| **CSV, Markdown, HTML** | Dữ liệu thô, ghi chú, trang web đơn giản |

Claude cũng **sửa tệp bạn tải lên**: thêm cột, sửa lỗi chính tả, đổi định dạng. Kết quả trả về là một tệp mới.

```prompt
tieu-de: Bảng ngân sách cá nhân bằng Excel
---
Tạo cho mình một tệp Excel quản lý chi tiêu cá nhân theo tháng.
Sheet 1 “Nhập liệu”: ngày, khoản chi, nhóm (ăn uống, đi lại, nhà cửa, giải trí, khác), số tiền.
Sheet 2 “Tổng hợp”: tổng theo nhóm, tỉ lệ phần trăm, so với hạn mức mình tự đặt cho từng nhóm. Ô nào vượt hạn mức thì tô đỏ.
Dùng công thức thật để khi mình nhập thêm thì bảng tự cập nhật. Điền sẵn 5 dòng ví dụ.
```

```prompt
tieu-de: Sửa một tệp có sẵn
---
Mình đính kèm tệp [tên tệp]. Hãy:
1. [Việc cần sửa thứ nhất]
2. [Việc cần sửa thứ hai]
Giữ nguyên mọi thứ khác, kể cả định dạng. Sửa xong hãy liệt kê những gì bạn đã đổi.
```

## Tệp hay artifact

| Bạn cần | Nên chọn |
|---|---|
| Nộp hoặc gửi một tệp đúng định dạng | **Tệp** |
| Một bảng tính có nhiều công thức phức tạp | **Tệp Excel** |
| Sản phẩm để sửa tiếp cùng Claude và chia sẻ bằng đường dẫn | **Artifact** |
| Chưa biết | Bắt đầu bằng artifact, cần thì xuất ra tệp sau |

> [!warning] Hai lưu ý
> - Tạo tệp tốn hạn mức hơn trò chuyện thường.
> - Tệp và trang web lạ có thể chứa chỉ dẫn độc hại nhằm đánh lừa Claude. Hãy để ý việc Claude đang làm, dừng lại khi thấy lạ. Bài [[an-toan-khi-giao-viec]] giải thích kỹ.

> [!todo]
> Dùng prompt “Bảng ngân sách cá nhân” ở trên. Tải tệp về, mở bằng Excel hoặc Google Sheets, nhập thử một khoản chi để xem công thức có chạy không.

```trac-nghiem
? Để Claude tạo được tệp Excel, bạn cần gì?
- Biết viết mã Python
* Tính năng tạo tệp và chạy mã đang bật trong phần Capabilities
- Gói Max trở lên
> Tính năng có ở mọi gói và thường bật sẵn. Bạn chỉ cần mô tả tệp mình muốn.
? Bạn cần một sản phẩm để cả nhóm cùng sửa và xem qua đường dẫn. Nên chọn gì?
- Tệp Word gửi qua email
* Một artifact, rồi chia sẻ bằng nút Share
- Ảnh chụp màn hình
> Artifact là sản phẩm “sống”, chia sẻ bằng đường dẫn và sửa tiếp được.
```

## Nguồn tham khảo

- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)
