---
tieu-de: Cho Claude làm việc với thư mục và màn hình của bạn
tom-tat: Cấp cho Claude một thư mục để đọc và sắp xếp tệp, hoặc cho nó bấm và gõ trên các ứng dụng. Mạnh nhất, và cũng cần ranh giới rõ nhất.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["máy tính", "computer use", "thư mục", "tệp", "desktop", "điều khiển", "màn hình", "sắp xếp tệp"]
---

> [!success]
> - Biết cấp cho Claude quyền vào một thư mục.
> - Hiểu computer use là gì, bật ở đâu, bị giới hạn ra sao.
> - Biết thứ tự ưu tiên giữa connector, trình duyệt và computer use.

## Cấp một thư mục

Trong Claude Desktop, bạn có thể cấp cho Claude quyền vào một thư mục. Trong thư mục đó, Claude đọc, sắp xếp và tạo tệp được. Các thư mục đã cấp nằm trong phần cài đặt, mục **Trusted folders**.

```prompt
tieu-de: Dọn thư mục Tải xuống, không xóa gì
khi-dung: Cấp quyền vào thư mục trước. Nên chạy thử trên một bản sao.
---
Hãy sắp xếp thư mục [Downloads] của mình:
1. Tạo các thư mục con: Tài liệu, Ảnh, Cài đặt, Bảng tính, Khác.
2. Chuyển từng tệp vào đúng thư mục theo loại tệp.
3. Những tệp trùng tên hoặc có vẻ là bản sao thì chuyển vào thư mục “Xem lại”, đừng xóa.

Không xóa bất cứ tệp nào. Không đổi tên tệp.
Xong thì lập danh sách: đã chuyển bao nhiêu tệp vào mỗi thư mục, và những tệp nào nằm trong “Xem lại”.
```

> [!tip] Hai thói quen tốt
> Dùng một thư mục làm việc riêng thay vì cấp cả ổ đĩa, và giữ bản sao lưu. Claude phải xin phép rõ ràng trước khi xóa vĩnh viễn một tệp, nhưng sửa và ghi đè thì vẫn có thể xảy ra.

## Computer use: Claude dùng chuột và bàn phím

Khi không có connector hay công cụ nào làm được việc, Claude có thể dùng thẳng máy tính của bạn: nhìn màn hình, bấm, gõ, mở ứng dụng. Tính năng này gọi là **computer use**.

- **Ở đâu**: Claude Desktop trên macOS và Windows.
- **Gói nào**: Pro, Max và Ultra có sẵn. Team và Enterprise đang ở giai đoạn beta và quản trị viên phải bật.
- **Bật thế nào**: cập nhật Claude Desktop, vào **Settings**, phần **Capabilities** (hoặc **System**, mục **This computer**) và bật **Enable computer use**.

Claude xin phép trước khi dùng mỗi ứng dụng. Bạn dừng được bất cứ lúc nào và chặn được từng ứng dụng.

| Loại ứng dụng | Claude được làm gì |
|---|---|
| Phần lớn ứng dụng | Thao tác đầy đủ |
| Trình duyệt, ứng dụng đầu tư và tiền mã hóa | Chỉ xem, không bấm, không gõ |
| Cửa sổ dòng lệnh, trình soạn mã | Bấm và cuộn, không gõ |
| Ứng dụng nghe nhạc, xem phim, đọc sách điện tử | Không được dùng |

Claude cũng tự tránh các hành động rủi ro cao như giao dịch hay nhập mật khẩu và số thẻ, và hỏi bạn trước khi gửi tin nhắn hoặc nộp biểu mẫu.

## Chọn đường nào

```bac
tieu-de: Thứ tự ưu tiên khi cần Claude thao tác
truc: Càng sang phải càng chậm và càng cần giám sát
Connector | Nhanh, chính xác, ít rủi ro nhất | Ưu tiên 1
Trình duyệt | Cho các bước cần đăng nhập, điền biểu mẫu trên web | Ưu tiên 2
Computer use | Khi không còn đường nào khác | Ưu tiên 3
```

> [!warning] Claude thấy mọi thứ trên màn hình
> Trước khi bật computer use, hãy đóng các tệp và cửa sổ nhạy cảm. Tránh dùng với ứng dụng ngân hàng, y tế, dịch vụ công. Máy phải thức và Claude Desktop phải mở trong suốt lúc làm. Thao tác trên màn hình cũng chậm hơn connector và có lúc phải làm lại.

> [!todo]
> Tạo một thư mục thử, chép vào 20 tệp lộn xộn từ thư mục Tải xuống, cấp quyền cho Claude và chạy prompt dọn thư mục ở trên.

```trac-nghiem
? Khi cần Claude lấy dữ liệu từ Google Drive, cách nào nên ưu tiên?
* Dùng connector Google Drive
- Bật computer use để Claude tự mở trình duyệt và bấm
- Chụp màn hình từng tệp
> Connector nhanh hơn, chính xác hơn và ít rủi ro hơn thao tác trên màn hình.
? Với trình duyệt đang mở trên máy bạn, computer use được làm gì?
- Bấm và gõ thoải mái
* Chỉ xem, không bấm, không gõ
- Không nhìn thấy gì
> Trình duyệt và các ứng dụng đầu tư chỉ ở mức xem. Việc trên web nên đi qua Claude in Chrome hoặc trình duyệt tích hợp.
```

## Nguồn tham khảo

- [Let Claude use your computer in Cowork](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork)
- [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)
- [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)
- [Set up computer use for Team and Enterprise plans](https://support.claude.com/en/articles/18483812-set-up-computer-use-for-team-and-enterprise-plans)
