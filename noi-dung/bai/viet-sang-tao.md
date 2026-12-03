---
tieu-de: Viết lách sáng tạo và nội dung mạng xã hội
tom-tat: Truyện ngắn, lời chúc, bài đăng, kịch bản video. Dùng Claude như bạn viết chung, để giọng văn vẫn là của bạn.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["viết", "sáng tạo", "truyện", "thơ", "bài đăng", "mạng xã hội", "kịch bản", "content", "giọng văn"]
---

> [!success]
> - Dùng Claude ở đúng chặng của việc viết: tìm ý, viết nháp, biên tập.
> - Giữ được giọng riêng của mình.
> - Biết các lưu ý về bản quyền và tính chân thật.

## Claude giỏi ở chặng nào

```bac
tieu-de: Ba chặng của một bài viết, ba vai của Claude
Tìm ý | Gợi mười hướng để bạn chọn một | Bạn đồng hành
Viết nháp | Dựng khung xương, bạn đắp thịt | Người viết chung
Biên tập | Soát nhịp câu, chỗ thừa, chỗ sáo | Biên tập viên
```

Phần chỉ bạn có: trải nghiệm thật, chi tiết thật và điều bạn muốn nói. Hãy đưa những thứ đó vào trước khi nhờ viết.

```so-sanh
chua-tot: Viết bài đăng Facebook về quán cà phê của mình.
tot: Viết bài đăng Facebook khoảng 80 chữ cho quán cà phê của mình. Chi tiết thật để dùng: quán nằm trong hẻm, có con mèo tên Mướp hay nằm trên quầy, sáng nay mưa nên mình tặng khách bánh quy nóng. Giọng kể chuyện nhỏ nhẹ, không dùng chữ “không gian chill” hay “check-in”.
vi-sao: Chi tiết thật là thứ làm bài viết khác với hàng nghìn bài cùng loại. Claude không thể tự biết về con mèo tên Mướp.
```

## Viết theo giọng của bạn

Dán vào ba bài bạn đã viết và ưng ý, bảo Claude học giọng đó trước khi viết bài mới. Mẫu prompt có sẵn ở bài [[vi-du-va-tai-lieu]].

## Vài prompt để bắt đầu

```prompt
tieu-de: Mười hướng cho một ý tưởng
---
Mình muốn viết [một truyện ngắn / một bài đăng / một kịch bản video 60 giây] về [chủ đề].
Cho mình 10 hướng tiếp cận thật khác nhau: mỗi hướng một câu mô tả và một câu mở đầu thử.
Ít nhất 3 hướng phải bất ngờ, không phải cách mà ai cũng nghĩ tới.
Mình sẽ chọn một hướng rồi tự viết, bạn chưa cần viết cả bài.
```

```prompt
tieu-de: Biên tập bản nháp của mình
---
Đây là bản nháp mình tự viết. Hãy làm biên tập viên, không viết lại hộ mình:
1. Gạch những câu sáo, những từ thừa.
2. Chỉ ra chỗ nhịp văn bị chùng.
3. Chỉ ra chi tiết nào đắt nhất, nên đẩy lên đầu.
4. Hỏi mình 3 câu về những chỗ còn mơ hồ.
Giữ nguyên giọng và từ ngữ của mình.

[dán bản nháp]
```

```prompt
tieu-de: Lịch nội dung một tháng
---
Mình quản lý trang [tên trang] về [lĩnh vực], khách là [mô tả]. Mỗi tuần mình đăng được [3] bài.
Lập lịch nội dung 4 tuần dạng bảng: ngày, chủ đề, dạng bài (kể chuyện, mẹo, hỏi đáp, hậu trường), câu mở đầu gợi ý, chi tiết thật mình cần chuẩn bị.
Không quá một phần ba số bài là bài bán hàng.
```

## Lưu ý về bản quyền và sự chân thật

> [!warning]
> - Đừng nhờ chép lại lời bài hát, bài thơ, đoạn sách của người khác. Hãy viết cái mới của riêng bạn.
> - Không dùng Claude để viết đánh giá giả, lời chứng thực giả hay nội dung mạo danh người khác.
> - Kiểm tra mọi dữ kiện trong bài trước khi đăng. Bài đứng tên bạn thì bạn chịu trách nhiệm.

> [!todo]
> Viết 5 dòng thô về một chuyện nhỏ xảy ra với bạn tuần này. Nhờ Claude gợi 10 hướng kể, chọn một hướng và tự viết thành một bài đăng ngắn.

```trac-nghiem
? Thứ gì Claude không thể tự có khi viết về bạn?
- Ngữ pháp đúng
* Chi tiết và trải nghiệm thật của bạn
- Bố cục mở, thân, kết
> Chi tiết thật là nguyên liệu chỉ bạn cung cấp được, và là thứ làm bài viết sống.
? Cách nhờ biên tập nào giữ được giọng của bạn?
- “Viết lại cho hay hơn”
* “Chỉ ra câu sáo và chỗ thừa, đừng viết lại hộ mình”
- “Viết theo phong cách chuyên nghiệp”
> Biên tập là chỉ ra và đặt câu hỏi. Viết lại hộ sẽ thay giọng bạn bằng giọng của mô hình.
```

## Nguồn tham khảo

- [What are some things I can use Claude for?](https://support.claude.com/en/articles/7996845-what-are-some-things-i-can-use-claude-for)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (dùng ví dụ để giữ giọng văn)
- [Claude Academy](https://academy.claude.com/), khóa AI Fluency for Creative Work
