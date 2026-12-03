---
tieu-de: Connectors: nối Claude với Gmail, Drive, Lịch và hơn thế
tom-tat: Cho Claude đọc và làm việc trong các ứng dụng bạn dùng hằng ngày, với đúng những quyền bạn cho phép.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["connector", "kết nối", "gmail", "google drive", "lịch", "calendar", "slack", "notion", "microsoft 365", "MCP", "ứng dụng"]
---

> [!success]
> - Hiểu connector là gì và Claude thấy được những gì qua nó.
> - Thêm và dùng được một connector.
> - Nắm các nguyên tắc an toàn khi kết nối.

## Connector là gì

**Connector** là đường nối giữa Claude và một ứng dụng của bạn. Qua đó Claude lấy được dữ liệu và làm được một số thao tác ngay trong ứng dụng ấy. Phía sau là một chuẩn mở tên là MCP (Model Context Protocol), nhưng bạn không cần biết kỹ thuật để dùng.

Nguyên tắc quan trọng: Claude có ==đúng những quyền bạn có== trong ứng dụng đó. Tệp nào bạn không mở được thì Claude cũng không thấy.

```trung-tam
tieu-de: Vài kết nối phổ biến
tam: Claude
Gmail | Đọc, tìm, soạn nháp thư
Google Calendar | Xem lịch, tìm giờ trống
Google Drive | Tìm và đọc tài liệu
Microsoft 365 | Outlook, OneDrive, SharePoint
Slack | Tìm và tóm tắt trao đổi
GitHub, Linear | Công việc của nhóm kỹ thuật
```

## Các loại connector

| Loại | Đặc điểm |
|---|---|
| **Có sẵn trong thư mục** | Do Anthropic và đối tác cung cấp, cài bằng vài cú bấm |
| **Tự thêm** (custom) | Bạn nhập địa chỉ một máy chủ MCP. Gói Free thêm được {{dk:connector.tu-them-mien-phi}} cái |
| **Tương tác** (interactive) | Hiện giao diện sống ngay trong cuộc trò chuyện, ví dụ một bảng điều khiển. Có nhãn Interactive |
| **Tiện ích cho máy tính** | Chạy tại chỗ trong Claude Desktop |

## Thêm một connector

1. Vào **Customize**, chọn **Connectors**. Hoặc bấm dấu cộng dưới ô nhập và rê chuột vào **Connectors**.
2. Bấm dấu cộng cạnh chữ Connectors để mở thư mục.
3. Chọn ứng dụng, đọc phần mô tả, bấm **Connect** hoặc **Install**.
4. Đăng nhập vào ứng dụng đó và đồng ý cấp quyền.

Ở gói Team và Enterprise, quản trị viên phải bật connector cho cả tổ chức trước, sau đó từng người tự đăng nhập.

## Dùng trong cuộc trò chuyện

1. Bấm dấu cộng hoặc gõ `/`, rê vào **Connectors**.
2. Bật những ứng dụng bạn muốn dùng cho cuộc trò chuyện này.
3. Nhờ như bình thường. Claude dùng connector khi thấy liên quan.

```hoi-thoai
tieu-de: Một buổi sáng có connector
ban: Hôm nay mình có những cuộc họp nào? Cuộc nào cần chuẩn bị tài liệu thì tìm giúp trong Drive.
claude: [Đang xem Google Calendar]
[Đang tìm trong Google Drive: “kế hoạch quý 1”]
Hôm nay bạn có 3 cuộc họp:

1. **9:00 Họp nhóm tuần**: không cần chuẩn bị.
2. **14:00 Duyệt kế hoạch quý 1**: mình tìm thấy tệp “Kế hoạch Q1 bản 3” sửa lần cuối hôm qua. Bạn muốn mình tóm tắt các thay đổi so với bản 2 không?
3. **16:30 Gặp khách hàng Minh Anh**: chưa có tài liệu nào trong Drive nhắc tới cuộc này.
```

## Kiểm soát quyền

- Bạn có thể đặt để Claude ==hỏi trước mỗi lần== dùng một công cụ của connector.
- Với thao tác có hậu quả như gửi thư, xóa tệp, tạo sự kiện, hãy giữ chế độ hỏi trước cho tới khi bạn thật sự tin quy trình.
- Tính năng beta mới: Claude có thể gửi tệp sang ứng dụng đã kết nối và lưu tệp từ đó về. Tính năng đang được mở dần cho gói trả phí.

> [!warning] Bốn nguyên tắc an toàn
> 1. Chỉ kết nối ứng dụng bạn tin và thật sự cần.
> 2. Ngắt kết nối khi không còn dùng.
> 3. Dịch vụ bên thứ ba xử lý dữ liệu theo điều khoản của riêng họ.
> 4. Connector tự thêm không được Anthropic kiểm duyệt. Hãy đọc kỹ yêu cầu cấp quyền trước khi đồng ý.

> [!todo]
> Kết nối một ứng dụng bạn dùng nhiều nhất, ví dụ Lịch. Hỏi: *“Tuần này mình bận nhất ngày nào, và còn khung giờ trống nào dài hơn 2 tiếng?”*

```trac-nghiem
? Qua connector Google Drive, Claude xem được những tệp nào?
- Mọi tệp trong công ty
* Chỉ những tệp mà chính bạn có quyền mở
- Chỉ những tệp bạn tạo trong tuần này
> Claude có đúng quyền truy cập của bạn trong mỗi dịch vụ, không hơn.
? Với thao tác gửi thư thay bạn, thiết lập nào an toàn hơn cho người mới?
* Để Claude hỏi trước mỗi lần thực hiện
- Cho phép tự động hoàn toàn
- Tắt hẳn connector
> Thao tác khó hoàn tác nên có bước bạn duyệt, ít nhất cho tới khi quen quy trình.
```

## Nguồn tham khảo

- [Use connectors to extend Claude's capabilities](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)
- [Use Google Workspace connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)
- [Use interactive connectors in Claude](https://support.claude.com/en/articles/13454812-use-interactive-connectors-in-claude)
- [Send files to connected apps and save files from them](https://support.claude.com/en/articles/18534325-send-files-to-connected-apps-and-save-files-from-them)
- [Manage Claude's tool access](https://support.claude.com/en/articles/13730515-manage-claude-s-tool-access)
