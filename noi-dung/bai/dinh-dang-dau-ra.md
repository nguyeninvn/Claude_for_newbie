---
tieu-de: Yêu cầu định dạng đầu ra đúng ý
tom-tat: Dài bao nhiêu, bảng hay đoạn văn, giọng nào, cho ai đọc. Nói trước thì khỏi phải sửa sau.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["định dạng", "độ dài", "bảng", "gạch đầu dòng", "giọng văn", "khuôn mẫu", "đầu ra"]
---

> [!success]
> - Có danh sách những thứ nên dặn về hình thức.
> - Biết nói điều mình muốn thay vì chỉ nói điều mình cấm.
> - Dùng được khuôn mẫu để nhận kết quả đồng đều.

## Năm thứ nên dặn

| Thứ cần dặn | Cách nói |
|---|---|
| **Độ dài** | “Dưới 100 chữ”, “đúng 5 gạch đầu dòng”, “một trang A4” |
| **Cấu trúc** | “Bảng 3 cột: việc, người làm, hạn”, “đoạn văn liền mạch, không gạch đầu dòng” |
| **Giọng văn** | “Thân mật như nhắn cho bạn”, “trang trọng, gửi đối tác” |
| **Người đọc** | “Cho học sinh lớp 8”, “cho giám đốc chỉ có 2 phút” |
| **Ngôn ngữ** | “Tiếng Việt, giữ nguyên thuật ngữ tiếng Anh trong ngoặc” |

## Nói điều muốn, đừng chỉ nói điều cấm

```so-sanh
chua-tot: Đừng viết dài dòng, đừng dùng gạch đầu dòng.
tot: Viết thành 2 đoạn văn liền mạch, mỗi đoạn 3 đến 4 câu.
vi-sao: Lời cấm chỉ cho biết điều không được làm, còn vô số cách khác để làm sai. Mô tả thẳng kết quả mong muốn thì Claude có đích để nhắm.
```

## Đưa khuôn để điền

Khi cần nhiều kết quả cùng hình thức, hãy đưa hẳn cái khuôn.

```prompt
tieu-de: Tóm tắt theo khuôn cố định
khi-dung: Hợp cho việc lặp lại hằng tuần: tóm tắt họp, điểm tin, báo cáo ngắn.
---
Tóm tắt [tài liệu đính kèm] theo đúng khuôn sau, không thêm mục nào khác:

Một câu chốt: (tối đa 25 chữ)
3 ý chính: (mỗi ý một dòng, bắt đầu bằng động từ)
Con số đáng nhớ: (tối đa 3 con số, kèm ý nghĩa)
Việc cần làm tiếp: (ai, làm gì, trước ngày nào)
Điều chưa rõ: (những gì tài liệu chưa trả lời)
```

## Khi kết quả là một sản phẩm, hãy gọi đúng tên

Claude không chỉ trả lời bằng chữ trong khung chat. Bạn có thể yêu cầu thẳng một tài liệu, một bảng tính, một bộ slide hay một tệp Word.

```luong
tieu-de: Nói rõ kết quả nằm ở đâu
Câu trả lời ngắn | Để đọc ngay trong cuộc trò chuyện
Tài liệu, slide, bản thiết kế | “Tạo giúp mình một doc” hoặc “làm bộ slide”
Tệp tải về | “Xuất ra tệp Word” hoặc “cho mình tệp Excel”
```

Hai bài [[artifacts]] và [[tao-va-sua-tep]] nói kỹ về các loại sản phẩm này.

> [!todo]
> Nhờ Claude giải thích “lãi kép” ba lần với ba định dạng: một câu cho trẻ 10 tuổi, một bảng so sánh với lãi đơn, và một ví dụ tính bằng số qua 5 năm.

```trac-nghiem
? Lời dặn nào giúp Claude nhiều nhất?
- “Đừng viết dở”
- “Viết ngắn thôi”
* “Viết đúng 3 câu, câu cuối là lời đề nghị cụ thể”
> Mô tả rõ kết quả mong muốn, đo đếm được, luôn hiệu quả hơn lời dặn chung chung.
? Bạn cần 10 bản tóm tắt cùng hình thức. Cách nào chắc ăn nhất?
* Đưa một khuôn có sẵn các mục và yêu cầu điền đúng khuôn
- Nhắc lại “viết giống nhau nhé” ở mỗi lần
- Chỉnh tay từng bản sau khi Claude viết
> Khuôn cố định cho kết quả đồng đều và tiết kiệm công sửa.
```

## Nguồn tham khảo

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (mục kiểm soát định dạng đầu ra)
- [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude) (nêu kết quả, định dạng và đầu vào khi giao việc)
