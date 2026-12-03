---
tieu-de: Email, tin nhắn và giao tiếp công việc
tom-tat: Viết nhanh hơn mà vẫn đúng giọng mình. Từ thư trả lời hằng ngày tới những email khó viết nhất.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["email", "thư", "tin nhắn", "giao tiếp", "trả lời khách", "gmail", "outlook", "giọng văn", "từ chối"]
---

> [!success]
> - Viết được email đúng giọng trong một hai lượt.
> - Xử lý được chuỗi thư dài và những email khó.
> - Biết dùng connector để Claude soạn nháp ngay trong hộp thư.

## Ba thứ cần nói khi nhờ viết thư

```luong
tieu-de: Thiếu một trong ba, thư sẽ chung chung
Người nhận là ai | Quan hệ với bạn, họ quan tâm điều gì
Bạn muốn họ làm gì | Một hành động cụ thể sau khi đọc
Giọng và độ dài | Thân hay trang trọng, mấy câu
```

```prompt
tieu-de: Email công việc cơ bản
---
Viết email gửi [người nhận, quan hệ với mình].
Mục đích: mình muốn họ [hành động cụ thể] trước [thời hạn].
Thông tin cần có: [các ý chính].
Giọng: [thân thiện nhưng chuyên nghiệp]. Dài tối đa [6 câu]. Có dòng tiêu đề.
Đưa 2 phương án: một ngắn gọn đi thẳng vào việc, một mềm mỏng hơn.
```

## Những email khó viết

```prompt
tieu-de: Từ chối mà không làm mất lòng
---
Mình cần từ chối [lời đề nghị / yêu cầu] của [ai]. Lý do thật: [lý do].
Viết email ngắn: cảm ơn cụ thể, từ chối rõ ràng trong một câu, không xin lỗi lặp lại, không hứa điều mình không làm.
Nếu hợp lý, gợi ý một phương án thay thế: [phương án, nếu có].
```

```prompt
tieu-de: Trả lời một email đang căng thẳng
---
Dưới đây là email mình nhận được. Mình đang khá bực nên cần bạn giúp giữ bình tĩnh.
1. Tóm tắt người gửi thật sự muốn gì và đang lo điều gì.
2. Chỉ ra câu nào dễ khiến mình phản ứng nhưng không cần đáp lại.
3. Viết thư trả lời: thừa nhận đúng điều họ đúng, nói rõ điều mình làm được và hạn chót, không đổ lỗi.

<email>
[dán email]
</email>
```

## Chuỗi thư dài

```prompt
tieu-de: Tóm tắt chuỗi thư 30 lượt
---
Đọc chuỗi thư dưới đây và cho mình:
1. Kết luận hiện tại, trong một câu.
2. Ai đang chờ ai làm gì.
3. Những điểm còn chưa thống nhất.
4. Việc mình cần làm ngay hôm nay.
Ghi rõ mỗi ý lấy từ thư của ai, ngày nào.
```

## Để Claude soạn ngay trong hộp thư

Khi đã kết nối Gmail hoặc Microsoft 365 (xem bài [[connectors]]), bạn có thể nhờ: *“Tìm các thư chưa trả lời từ khách hàng trong 3 ngày qua và soạn nháp trả lời cho từng thư.”* Trong Outlook với tiện ích Claude, thư nháp mở trong khung soạn thư và chờ bạn bấm gửi.

> [!warning] Luôn là bạn bấm gửi
> Đọc lại mọi thư trước khi gửi: tên người nhận, con số, ngày tháng, tệp đính kèm. Với người mới, đừng cho Claude quyền tự gửi thư.

## Giữ giọng của mình

Dán 3 email bạn từng viết và ưng ý, rồi nhờ Claude học giọng đó (xem bài [[vi-du-va-tai-lieu]]). Nếu viết thư nhiều, hãy đưa mẫu vào Instructions hoặc làm thành một skill.

> [!todo]
> Chọn một email bạn đang ngại viết. Dùng một trong ba prompt ở trên, sửa hai lượt, rồi gửi.

```trac-nghiem
? Thông tin nào quan trọng nhất khi nhờ Claude viết email?
- Phông chữ muốn dùng
* Người nhận là ai và bạn muốn họ làm gì sau khi đọc
- Số ký tự chính xác
> Biết người nhận và hành động mong muốn, Claude chọn được nội dung và giọng phù hợp.
? Sau khi Claude soạn xong thư trả lời khách, bạn nên làm gì?
- Cho gửi tự động để tiết kiệm thời gian
* Đọc lại tên, con số, ngày tháng rồi tự bấm gửi
- Nhờ Claude tự kiểm tra rồi gửi
> Bạn chịu trách nhiệm về thư đứng tên mình. Bước đọc lại không nên bỏ.
```

## Nguồn tham khảo

- [Use Google Workspace connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)
- [Connect to Microsoft 365](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365)
- [Claude for Microsoft 365](https://claude.com/claude-for-excel) (thư nháp trong Outlook chờ bạn gửi)
