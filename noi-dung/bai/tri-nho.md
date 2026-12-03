---
tieu-de: Trí nhớ, tìm lại hội thoại cũ và chat ẩn danh
tom-tat: Claude nhớ gì về bạn, nhớ ở đâu, và bạn điều khiển trí nhớ đó thế nào.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["trí nhớ", "memory", "tìm hội thoại cũ", "chat search", "ẩn danh", "incognito", "quên", "nhớ", "monthly recap"]
---

> [!success]
> - Phân biệt ba thứ: ngữ cảnh, trí nhớ và tìm lại hội thoại.
> - Xem, sửa, xóa được những gì Claude nhớ về mình.
> - Biết khi nào nên dùng chat ẩn danh.

## Ba thứ dễ nhầm

| | Là gì | Phạm vi |
|---|---|---|
| **Ngữ cảnh** | Mọi thứ trong cuộc trò chuyện đang mở | Một cuộc trò chuyện |
| **Trí nhớ** (memory) | Những điều về bạn mà Claude ghi lại theo từng chủ đề | Nhiều cuộc trò chuyện |
| **Tìm lại hội thoại** (chat search) | Claude lục lại các cuộc trò chuyện cũ khi bạn hỏi | Gói trả phí |

## Trí nhớ hoạt động thế nào

Trí nhớ được bật sẵn ở các gói Free, Pro, Max và Ultra. Trong lúc trò chuyện, Claude ghi lại những điều đáng nhớ thành ==từng mục theo chủ đề==, ví dụ nghề nghiệp, dự án đang làm, cách bạn thích được trả lời. Bạn cũng có thể nói thẳng:

```hoi-thoai
tieu-de: Dạy Claude nhớ và quên
ban: Hãy nhớ: mình là giáo viên dạy Toán lớp 9, và mình thích câu trả lời ngắn, có ví dụ bằng số.
claude: Mình đã ghi nhớ hai điều: bạn dạy Toán lớp 9, và bạn thích câu trả lời ngắn kèm ví dụ bằng số. Từ giờ mình sẽ áp dụng trong các cuộc trò chuyện sau.
ban: Quên chuyện mình từng nói về việc chuyển trường nhé, mình không muốn lưu.
claude: Mình đã xóa mục đó khỏi trí nhớ.
```

## Xem và sửa trí nhớ

1. Vào **Settings**, mục **Your Claude**.
2. Bật hoặc tắt **Generate memory from chats**.
3. Bấm **Manage** cạnh **Your memory** để xem từng chủ đề, sửa hoặc xóa.

Hai lựa chọn mạnh tay hơn:

- **Pause memory**: giữ những gì đã nhớ nhưng ngừng dùng và ngừng ghi thêm.
- **Reset memory**: xóa vĩnh viễn toàn bộ, kể cả trí nhớ của các dự án.

> [!warning] Xóa cuộc trò chuyện không xóa trí nhớ
> Nếu Claude đã ghi nhớ một điều từ cuộc trò chuyện, xóa cuộc trò chuyện đó không làm mất mục đã nhớ. Bạn phải xóa mục đó trong phần quản lý trí nhớ.

## Những gì không được lưu

- Chủ đề nhạy cảm như sức khỏe hay chính trị ==mặc định không được lưu==. Muốn lưu thì bạn tự bật **Include sensitive topics in memory**.
- Một số dữ liệu không bao giờ được lưu, ví dụ số giấy tờ tùy thân và số tài khoản ngân hàng.

## Tìm lại hội thoại cũ

Với gói trả phí, bạn có thể hỏi: *“Lần trước mình với bạn bàn gì về kế hoạch marketing quý 4?”* Claude sẽ tìm trong các cuộc trò chuyện cũ. Tắt tính năng này bằng công tắc **Search and reference chats** trong cùng trang cài đặt.

Trí nhớ và tìm kiếm tôn trọng ranh giới của Project: mỗi dự án có trí nhớ riêng, và các cuộc trò chuyện trong dự án chỉ được tìm trong dự án đó.

## Ba cấp độ riêng tư

```bac
tieu-de: Chọn mức ghi nhớ cho từng cuộc trò chuyện
truc: Càng sang phải càng ít dấu vết
Trò chuyện thường | Lưu vào lịch sử, có thể được ghi nhớ | Mặc định
Tắt trí nhớ cho một cuộc | Bấm dấu cộng và tắt Memory trước tin nhắn đầu tiên. Vẫn lưu trong lịch sử | Riêng hơn
Chat ẩn danh | Bấm biểu tượng con ma. Không lưu lịch sử, không ghi nhớ, không tìm lại được | Riêng nhất
```

Lưu ý: chat ẩn danh không tạo được tệp và không chạy được mã.

## Hai tiện ích đi kèm

- **Chuyển trí nhớ từ công cụ AI khác**: Claude có tính năng thử nghiệm để nhập trí nhớ từ nơi khác, hoặc xuất trí nhớ ra để sao lưu.
- **Tổng kết tháng**: trong Settings, mục **Reflect**, bạn xem được các chủ đề mình dành thời gian, ngày dùng nhiều nhất và vài nhận xét về cách bạn làm việc với Claude. Tính năng này cần bật trí nhớ.

> [!todo]
> Mở phần quản lý trí nhớ và đọc những gì Claude đang nhớ về bạn. Sửa một mục chưa đúng, xóa một mục bạn không muốn lưu.

```trac-nghiem
? Bạn xóa một cuộc trò chuyện. Những gì Claude đã ghi nhớ từ cuộc đó sẽ ra sao?
- Tự động bị xóa theo
* Vẫn còn, bạn phải xóa riêng trong phần quản lý trí nhớ
- Chuyển sang chế độ ẩn danh
> Trí nhớ và lịch sử trò chuyện là hai thứ tách biệt.
? Chat ẩn danh khác trò chuyện thường thế nào?
- Dùng mô hình mạnh hơn
* Không lưu vào lịch sử, không ghi vào trí nhớ
- Không giới hạn số lượt hỏi
> Chat ẩn danh dành cho những điều bạn không muốn để lại dấu vết trong tài khoản.
```

## Nguồn tham khảo

- [Use Claude's chat search and memory to build on previous context](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)
- [Use incognito chats](https://support.claude.com/en/articles/12260368-use-incognito-chats)
- [Import and export your memory from Claude](https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude)
- [See your monthly recap](https://support.claude.com/en/articles/15672559-see-your-monthly-recap)
