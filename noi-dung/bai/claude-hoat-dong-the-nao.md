---
tieu-de: Claude “nghĩ” thế nào: đoán chữ, token và mặt bàn ngữ cảnh
tom-tat: Ba khái niệm nền giúp bạn hiểu vì sao Claude giỏi, vì sao đôi khi nó quên, và vì sao nó có thể bịa.
thoi-luong: 10
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["token", "cửa sổ ngữ cảnh", "context window", "mô hình ngôn ngữ", "LLM", "ảo giác", "mốc kiến thức"]
---

> [!success]
> - Giải thích được “mô hình ngôn ngữ” bằng lời của mình.
> - Hiểu token là gì và vì sao mọi giới hạn đều tính bằng token.
> - Biết cửa sổ ngữ cảnh là gì và khi nào nên mở cuộc trò chuyện mới.

## Claude viết bằng cách đoán phần tiếp theo

Bạn không cần biết toán để hiểu ý chính. Mô hình ngôn ngữ được huấn luyện để làm một việc: nhìn đoạn văn đang có và đoán phần nào nên xuất hiện tiếp theo. Lặp lại việc đoán đó hàng nghìn lần, ta có một câu trả lời hoàn chỉnh.

```du-doan
cau: Thủ đô của Việt Nam là
Hà Nội | 95
một | 3
thành | 2
chu-thich: Mô hình cân nhắc nhiều khả năng rồi chọn phần tiếp theo hợp lý nhất. Con số ở đây chỉ để minh họa.
```

Từ cách làm việc này suy ra hai điều quan trọng:

- Claude rất giỏi những gì có **khuôn mẫu ngôn ngữ**: viết, tóm tắt, giải thích, dịch, lập luận.
- Claude ==không tra sổ sự thật==. Khi không chắc, nó vẫn có thể viết ra một câu nghe rất trôi chảy nhưng sai. Hiện tượng này gọi là **ảo giác**, bài [[khi-claude-sai]] chỉ cách đề phòng.

Các mô hình mới còn có bước **suy nghĩ** trước khi trả lời: tự lập luận, thử vài hướng rồi mới viết. Bạn sẽ gặp lại điều này ở bài [[yeu-cau-suy-nghi]].

## Token: đơn vị đo của Claude

Claude không đọc theo chữ cái hay theo từ, mà theo **token**, tức những mảnh chữ nhỏ.

```the-token
cau: Claude đọc văn bản theo từng mảnh nhỏ, gọi là token.
chu-thich: Cách cắt thật do bộ tách token của mô hình quyết định, hình này chỉ để bạn hình dung.
```

Vì sao người dùng bình thường cần biết? Vì ==mọi giới hạn đều tính bằng token==: cuộc trò chuyện dài tới đâu, bạn dùng được bao nhiêu trong một ngày, một tệp có quá lớn không. Theo tài liệu của Anthropic, 1 triệu token ứng với khoảng 555 nghìn từ. Với tiếng Việt, con số có thể khác.

## Cửa sổ ngữ cảnh: mặt bàn làm việc

**Cửa sổ ngữ cảnh** là trí nhớ làm việc của Claude trong một cuộc trò chuyện. Hãy hình dung một mặt bàn: mọi tin nhắn, tệp bạn tải lên, kết quả tìm web đều phải đặt lên đó. Một phần mặt bàn còn phải để dành cho câu trả lời.

Các mô hình mới nhất có mặt bàn tới {{dk:ngu-canh.toi-da}}, các mô hình khác nhỏ hơn. Khi cuộc trò chuyện quá dài, Claude tóm tắt phần cũ để lấy chỗ, nên chi tiết ở đầu có thể mờ dần.

```cong-cu
ten: ngu-canh
```

> [!tip] Khi nào nên mở cuộc trò chuyện mới
> - Khi bạn chuyển sang một chủ đề khác hẳn.
> - Khi cuộc trò chuyện đã rất dài và Claude bắt đầu quên điều đã thống nhất.
> - Khi bạn sắp chạm giới hạn sử dụng: cuộc trò chuyện càng dài, mỗi lượt hỏi càng tốn.

## Mốc kiến thức

Mỗi mô hình ngừng “học” ở một thời điểm. Với các mô hình hiện nay, mốc đó là khoảng {{dk:kien-thuc.moc}}. Sau mốc này, Claude chỉ biết khi nó tìm web hoặc khi bạn đưa tài liệu.

> [!warning]
> Hỏi về giá cả, luật mới, tin tức, phiên bản phần mềm mà không bật tìm web là cách dễ nhận câu trả lời cũ nhất.

## Vì sao hỏi hai lần ra hai câu trả lời

Việc “chọn phần tiếp theo” có một chút ngẫu nhiên có chủ đích, để văn bản tự nhiên hơn. Vì thế cùng một câu hỏi, hai lần có thể cho hai cách diễn đạt. Đây là đặc điểm, không phải lỗi: chưa ưng thì cứ bảo Claude viết lại theo hướng khác.

```trac-nghiem
? Vì sao Claude có thể đưa ra thông tin sai với giọng rất tự tin?
- Vì nó cố tình đánh lừa người dùng
* Vì nó tạo ra phần tiếp theo nghe hợp lý, chứ không tra cứu một kho sự thật
- Vì máy chủ bị quá tải
> Mô hình ngôn ngữ soạn văn bản theo khả năng hợp lý. Nghe trôi chảy không có nghĩa là đúng.
? Cuộc trò chuyện của bạn đã kéo rất dài và Claude quên yêu cầu ở đầu. Nên làm gì?
- Viết HOA toàn bộ yêu cầu để Claude chú ý
* Mở cuộc trò chuyện mới, tóm tắt lại những điều đã thống nhất
- Chờ một ngày rồi hỏi lại trong cuộc trò chuyện cũ
> Mặt bàn đã chật. Mở cuộc trò chuyện mới với bản tóm tắt gọn là cách nhanh và ít tốn hạn mức nhất.
? Token là gì?
- Mật khẩu để đăng nhập Claude
- Số lượt hỏi mỗi ngày
* Những mảnh chữ nhỏ mà mô hình dùng để đọc và viết
> Mọi giới hạn về độ dài và mức sử dụng đều được đo bằng token.
```

## Nguồn tham khảo

- [How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)
- [How up-to-date is Claude's training data?](https://support.claude.com/en/articles/8114494-how-up-to-date-is-claude-s-training-data)
- [Models overview](https://platform.claude.com/docs/en/models/overview), tài liệu nền tảng Claude (phần ghi chú về cửa sổ ngữ cảnh)
