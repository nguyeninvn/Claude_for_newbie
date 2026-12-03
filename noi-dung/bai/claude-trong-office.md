---
tieu-de: Claude trong Excel, Word, PowerPoint, Outlook và nơi làm việc nhóm
tom-tat: Không cần chép qua chép lại. Claude nằm ngay trong các ứng dụng văn phòng, trong Slack và cả trong cuộc họp.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["excel", "word", "powerpoint", "outlook", "microsoft 365", "office", "google docs", "google workspace", "slack", "claude tag", "meetings", "add-in"]
---

> [!success]
> - Biết cài Claude vào bộ Microsoft 365.
> - Phân biệt “tiện ích trong Office” với “connector”.
> - Biết Claude đang có mặt ở những nơi làm việc nhóm nào.

## Claude for Microsoft 365

Đây là bộ tiện ích (add-in) đưa Claude vào ngay trong Excel, PowerPoint, Word và Outlook. Bản cho Excel, PowerPoint và Word đã phát hành chính thức cho mọi gói trả phí. Bản cho Outlook đang ở giai đoạn beta.

Cài cho cá nhân:

1. Mở trang **Claude for Microsoft 365** trên chợ ứng dụng của Microsoft (Microsoft Marketplace, còn gọi là AppSource).
2. Bấm **Get it now** để cài.
3. Mở Excel, Word hoặc PowerPoint, kích hoạt tiện ích và đăng nhập bằng tài khoản Claude.

```trung-tam
tieu-de: Một cuộc trò chuyện đi qua cả bốn ứng dụng
tam: Claude
Outlook | Lọc hộp thư, soạn nháp trả lời để bạn bấm gửi
Word | Viết và sửa, mọi thay đổi hiện dưới dạng theo dõi thay đổi
Excel | Hỏi về ô bất kỳ, sửa giả định mà không làm vỡ công thức
PowerPoint | Dựng slide theo đúng mẫu có sẵn của bạn
```

Điểm đáng giá nhất: ==ngữ cảnh đi theo bạn giữa các ứng dụng==. Bạn bắt đầu từ một email trong Outlook, mở bản tóm tắt trong Word, dựng mô hình trong Excel rồi làm slide, mà không phải giải thích lại.

Mọi chỉnh sửa đều để bạn duyệt: thay đổi có theo dõi trong Word, ô được tô sáng trong Excel, thư nháp nằm chờ trong Outlook. Không có gì được gửi đi khi bạn chưa bấm.

```prompt
tieu-de: Trong Excel: hiểu một bảng tính người khác làm
---
Mình vừa nhận bảng tính này từ đồng nghiệp. Hãy:
1. Giải thích từng sheet dùng để làm gì.
2. Chỉ ra các ô chứa giả định quan trọng mà nếu đổi thì kết quả cuối thay đổi nhiều nhất.
3. Tìm các công thức có dấu hiệu lỗi hoặc tham chiếu sai.
Chưa sửa gì cả, chỉ báo cáo.
```

## Tiện ích trong Office và connector khác nhau thế nào

| | Tiện ích trong Office | Connector Microsoft 365 |
|---|---|---|
| Bạn đang ở đâu | Trong Excel, Word, PowerPoint, Outlook | Trong ứng dụng Claude |
| Claude làm gì | Sửa trực tiếp tệp đang mở | Tìm và đọc thư, tệp trên OneDrive, SharePoint, và làm một số thao tác |
| Hợp khi | Bạn đang làm việc trên một tệp cụ thể | Bạn cần gom thông tin từ nhiều nơi |

## Google Workspace

Có hai lớp tương tự cho người dùng Google:

- **Connector Google Workspace** để Claude đọc Gmail, Lịch và tài liệu trong Drive. Xem bài [[connectors]].
- **Claude trong Google Docs, Sheets và Slides**, đang ở giai đoạn beta cho các gói trả phí.

## Nơi làm việc nhóm

- **Claude Tag trong Slack** (gói Team và Enterprise): gắn thẻ Claude ngay trong một cuộc trao đổi để giao việc, trong lúc cả nhóm tiếp tục việc khác.
- **Claude Meetings** (beta, gói Team và Enterprise): thêm Claude vào cuộc gọi Google Meet như một người tham dự nhìn thấy được. Claude ghi chú, trả lời câu hỏi và tạo tài liệu, bảng trắng, slide ngay trong cuộc họp.

> [!warning]
> Ở nơi làm việc, việc dùng các công cụ này thường do bộ phận IT quyết định. Hãy hỏi trước khi cài tiện ích hoặc kết nối tài khoản công ty, và tuân thủ quy định bảo mật dữ liệu.

> [!todo]
> Nếu bạn dùng gói trả phí và có Microsoft 365: cài tiện ích, mở một bảng tính cũ của bạn và thử prompt “hiểu một bảng tính” ở trên.

```trac-nghiem
? Trong Word, những chỗ Claude sửa sẽ hiện ra thế nào?
- Tự ghi đè, không để lại dấu vết
* Dưới dạng thay đổi có theo dõi để bạn duyệt
- Thành một tệp mới gửi qua email
> Mọi chỉnh sửa đều chờ bạn chấp nhận: theo dõi thay đổi trong Word, ô tô sáng trong Excel, thư nháp trong Outlook.
? Claude Tag là gì?
- Một loại mô hình mới
- Tính năng gắn nhãn cho cuộc trò chuyện
* Cách gắn thẻ Claude trong Slack để giao việc, dành cho gói Team và Enterprise
> Claude Tag đưa Claude vào ngay các cuộc trao đổi nhóm trên Slack.
```

## Nguồn tham khảo

- [Claude for Microsoft 365](https://claude.com/claude-for-excel), trang giới thiệu chính thức
- [Collaborate with Claude across Excel, PowerPoint, Word and Outlook](https://claude.com/blog/collaborate-with-claude-across-excel-powerpoint-word-and-outlook), blog của Claude
- [Use Claude in Google Docs, Sheets, and Slides](https://support.claude.com/en/articles/16951679-use-claude-in-google-docs-sheets-and-slides)
- [Connect to Microsoft 365](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365)
- [Use Claude Meetings](https://support.claude.com/en/articles/18325154-use-claude-meetings)
- [Introducing Claude Tag](https://www.anthropic.com/news/introducing-claude-tag), Anthropic, 23/06/2026
