---
tieu-de: Họp hành: chuẩn bị, biên bản và việc cần làm
tom-tat: Claude giúp ở cả ba chặng của một cuộc họp, để họp ngắn hơn và sau họp ai cũng biết mình phải làm gì.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["họp", "biên bản", "meeting", "chương trình họp", "việc cần làm", "ghi chú", "claude meetings", "google meet"]
---

> [!success]
> - Chuẩn bị được chương trình họp có mục tiêu rõ.
> - Biến ghi chú lộn xộn thành biên bản và danh sách việc.
> - Biết Claude Meetings là gì.

## Ba chặng

```dong-thoi-gian
tieu-de: Claude giúp gì ở mỗi chặng
Trước họp | Chương trình và tài liệu | Mục tiêu, câu hỏi cần quyết, tóm tắt tài liệu nền
Trong họp | Ghi chú | Bạn ghi nhanh, hoặc dùng Claude Meetings nếu tổ chức của bạn có
Sau họp | Biên bản và theo dõi | Quyết định, việc cần làm, thư gửi mọi người
```

```prompt
tieu-de: Chương trình cho một cuộc họp 30 phút
---
Mình sắp chủ trì cuộc họp [chủ đề] với [những ai], dài [30 phút].
Điều mình cần đạt được khi họp xong: [quyết định hoặc kết quả cụ thể].
Hãy soạn chương trình họp: từng mục có thời lượng, người dẫn, và câu hỏi cần trả lời.
Thêm phần “đọc trước” dài tối đa 5 dòng để gửi kèm lời mời.
Nếu mục tiêu của mình không cần họp mà chỉ cần một email, hãy nói thẳng.
```

```prompt
tieu-de: Từ ghi chú lộn xộn tới biên bản
khi-dung: Dán ghi chú thô hoặc bản ghi lời nói của cuộc họp.
---
Dưới đây là ghi chú thô của cuộc họp. Hãy viết biên bản theo khuôn:

Cuộc họp: (tên, ngày, người tham dự)
Đã quyết định: (mỗi quyết định một dòng, viết thành câu khẳng định)
Việc cần làm: (bảng 3 cột: việc, người phụ trách, hạn chót)
Còn bỏ ngỏ: (câu hỏi chưa có lời đáp)

Chỉ dùng thông tin có trong ghi chú. Việc nào chưa rõ người phụ trách hoặc hạn chót thì ghi “chưa rõ”, đừng tự điền.

<ghi_chu>
[dán ghi chú]
</ghi_chu>
```

```prompt
tieu-de: Thư theo dõi sau họp
---
Dựa trên biên bản ở trên, viết email gửi cả nhóm: 2 câu tóm tắt kết quả, bảng việc cần làm, ngày họp tiếp theo.
Viết thêm một tin nhắn riêng, ngắn, cho [tên] về việc [việc của người đó].
```

## Claude Meetings

Với gói Team và Enterprise, **Claude Meetings** đang được mở ở giai đoạn beta: bạn thêm Claude vào cuộc gọi Google Meet như một người tham dự mà ai cũng nhìn thấy. Claude ghi chú, trả lời câu hỏi và tạo tài liệu, bảng trắng, slide ngay trong cuộc họp.

> [!warning] Phép lịch sự và quy định
> Hãy báo cho mọi người biết khi cuộc họp được ghi lại hoặc có AI tham dự, và tuân theo quy định của công ty về ghi âm, ghi hình.

## Làm một lần, dùng mãi

Nếu tuần nào bạn cũng viết biên bản theo cùng một mẫu, hãy biến mẫu đó thành một skill (xem bài [[skills-va-plugins]]). Từ đó bạn chỉ cần dán ghi chú và nói “viết biên bản”.

> [!todo]
> Sau cuộc họp tới, dán ghi chú của bạn vào prompt biên bản. So sánh với biên bản bạn vẫn tự viết.

```trac-nghiem
? Vì sao trong prompt biên bản có câu “chưa rõ thì ghi chưa rõ, đừng tự điền”?
* Để Claude không bịa ra người phụ trách hay hạn chót không ai nói tới
- Để biên bản ngắn hơn
- Vì Claude không biết tên người
> Một cái tên hay một hạn chót bị điền bừa trong biên bản gây hậu quả thật.
? Claude Meetings hiện dành cho ai?
- Mọi gói, kể cả Free
* Gói Team và Enterprise, đang ở giai đoạn beta
- Chỉ người dùng ở Mỹ
> Theo ghi chú phát hành ngày 12/11/2026, Claude Meetings đang beta trên Team và Enterprise.
```

## Nguồn tham khảo

- [Use Claude Meetings](https://support.claude.com/en/articles/18325154-use-claude-meetings)
- [Release notes](https://support.claude.com/en/articles/12138966-release-notes) (mục ngày 12/11/2026)
- [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
