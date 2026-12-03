---
tieu-de: Cho ví dụ và đưa tài liệu
tom-tat: Một ví dụ tốt thay được cả đoạn mô tả. Học cách đưa mẫu, đưa tài liệu và ngăn các phần lẫn vào nhau.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["ví dụ", "few-shot", "mẫu", "thẻ XML", "tài liệu dài", "trích dẫn", "giọng văn"]
---

> [!success]
> - Biết đưa ví dụ mẫu để Claude bắt đúng giọng và hình thức.
> - Dùng được “thẻ” để tách các phần của một prompt dài.
> - Biết cách hỏi về tài liệu dài để giảm bịa.

## Ví dụ: cách nhanh nhất để nói “như thế này này”

Bạn tả giọng văn mình thích cả đoạn cũng không bằng dán vào hai, ba mẫu. Theo tài liệu của Anthropic, đưa ví dụ là một trong những cách đáng tin cậy nhất để điều khiển hình thức, giọng điệu và cấu trúc của câu trả lời.

Ba lời khuyên khi đưa ví dụ:

1. **Đưa từ 3 đến 5 ví dụ** nếu có thể. Chỉ một ví dụ thì Claude dễ bắt chước quá sát.
2. **Chọn ví dụ khác nhau** về nội dung nhưng giống nhau ở điểm bạn muốn giữ, chẳng hạn độ dài hoặc giọng văn.
3. **Đánh dấu rõ đâu là ví dụ**, để Claude không nhầm ví dụ với việc cần làm.

```prompt
tieu-de: Viết theo giọng của mình
khi-dung: Dán vào 3 bài bạn đã viết và ưng ý nhất.
---
Dưới đây là 3 bài đăng mình đã viết. Hãy học giọng văn, độ dài và cách mở bài của mình.

<vi_du>
[dán bài 1]
</vi_du>
<vi_du>
[dán bài 2]
</vi_du>
<vi_du>
[dán bài 3]
</vi_du>

Bây giờ hãy viết một bài mới cùng giọng đó về chủ đề: [chủ đề]. Đừng lặp lại ý của các ví dụ.
```

## Thẻ: nhãn dán cho từng phần

Những dòng như `<vi_du>` ở trên gọi là **thẻ XML**. Nghe kỹ thuật nhưng thật ra chỉ là nhãn dán: mở bằng `<ten>`, đóng bằng `</ten>`. Tên thẻ do bạn tự đặt, miễn là dễ hiểu và dùng nhất quán.

Thẻ có ích khi prompt có nhiều phần dễ lẫn vào nhau: hướng dẫn, tài liệu, ví dụ, dữ liệu.

```trung-tam
tieu-de: Một prompt dài, mỗi phần một nhãn
tam: Prompt
tai_lieu | Văn bản để Claude đọc
vi_du | Mẫu để Claude noi theo
du_lieu | Bảng số, danh sách
huong_dan | Việc cần làm với những thứ trên
dinh_dang | Kết quả trông ra sao
luu_y | Điều cần tránh
```

## Hỏi về tài liệu dài

Khi bạn dán hoặc tải lên tài liệu dài, có ba thói quen giúp câu trả lời bám sát tài liệu hơn:

- **Tài liệu ở trên, câu hỏi ở cuối.**
- **Yêu cầu trích trước, trả lời sau.** Bảo Claude chép ra những câu liên quan rồi mới kết luận. Cách này giúp câu trả lời bám vào chữ nghĩa thật trong tài liệu.
- **Cho phép nói “không có”.** Nếu không dặn, Claude có xu hướng cố tìm ra một câu trả lời.

```prompt
tieu-de: Hỏi tài liệu, có trích dẫn
khi-dung: Dùng cho hợp đồng, quy định, báo cáo, tức những thứ không được phép hiểu sai.
---
<tai_lieu>
[dán tài liệu, hoặc đính kèm tệp]
</tai_lieu>

Câu hỏi: [câu hỏi của bạn]

Cách trả lời:
1. Trích nguyên văn các câu trong tài liệu có liên quan, ghi rõ nằm ở mục nào.
2. Dựa trên các câu đã trích để trả lời.
3. Nếu tài liệu không có thông tin, hãy nói “tài liệu không đề cập” và đừng suy đoán.
```

> [!todo]
> Tìm ba tin nhắn hoặc email bạn viết mà ưng ý. Dùng prompt “Viết theo giọng của mình” để nhờ Claude viết cái thứ tư.

```trac-nghiem
? Vì sao nên đưa vài ví dụ khác nhau thay vì một ví dụ duy nhất?
* Để Claude nhận ra điểm chung cần giữ, thay vì chép lại sát một mẫu
- Vì Claude không đọc được ví dụ đơn lẻ
- Để prompt dài hơn
> Với một ví dụ, Claude dễ bắt chước cả những chi tiết ngẫu nhiên. Vài ví dụ đa dạng làm lộ ra khuôn mẫu bạn thật sự muốn.
? Thẻ như <tai_lieu> … </tai_lieu> dùng để làm gì?
- Bật một tính năng ẩn của Claude
* Tách bạch các phần của prompt để Claude không nhầm lẫn
- Làm cho câu trả lời dài hơn
> Thẻ chỉ là nhãn dán do bạn đặt tên, giúp phân biệt tài liệu, ví dụ và hướng dẫn.
```

## Nguồn tham khảo

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (các mục về ví dụ, thẻ XML và tài liệu dài)
