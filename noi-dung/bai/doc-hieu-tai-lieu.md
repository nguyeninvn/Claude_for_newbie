---
tieu-de: Đọc hiểu và tóm tắt tài liệu khó
tom-tat: Bài báo khoa học, hợp đồng, giáo trình dày. Đọc theo ba lớp cùng Claude để hiểu nhanh mà không hiểu sai.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["tóm tắt", "đọc hiểu", "tài liệu", "pdf", "bài báo", "giáo trình", "hợp đồng", "trích dẫn"]
---

> [!success]
> - Đọc một tài liệu dài theo ba lớp, từ nông tới sâu.
> - Biết cách hỏi để Claude bám vào chữ nghĩa trong tài liệu.
> - Nhận ra giới hạn của việc đọc qua tóm tắt.

## Đọc theo ba lớp

```luong
tieu-de: Từ toàn cảnh tới chi tiết
Lớp 1: Toàn cảnh | Tài liệu nói về gì, cho ai, kết luận chính là gì
Lớp 2: Bộ khung | Dàn ý từng phần, thuật ngữ quan trọng
Lớp 3: Đào sâu | Hỏi đáp từng điểm, yêu cầu trích dẫn
```

Mỗi lớp là một lượt hỏi. Đừng bắt một prompt làm cả ba việc.

```prompt
tieu-de: Lớp 1, bản đồ của tài liệu
khi-dung: Đính kèm tệp trước khi gửi.
---
Đọc tài liệu đính kèm và cho mình bản đồ tổng quát:
1. Một câu: tài liệu này nói về điều gì.
2. Ai viết, viết cho ai, nhằm mục đích gì.
3. 5 ý chính, mỗi ý một dòng, kèm số trang hoặc tên mục.
4. Phần nào mình nên đọc kỹ nếu chỉ có 15 phút, và vì sao.
Mình là [sinh viên năm hai ngành kinh tế], chưa quen với [chủ đề].
```

```prompt
tieu-de: Lớp 2, bảng thuật ngữ
---
Liệt kê các thuật ngữ quan trọng trong tài liệu thành bảng 3 cột: thuật ngữ, nghĩa bằng lời thường, câu trong tài liệu mà thuật ngữ đó xuất hiện lần đầu.
Sắp xếp theo thứ tự nên học trước, học sau.
```

```prompt
tieu-de: Lớp 3, hỏi sâu có trích dẫn
---
Về tài liệu này, mình muốn hỏi: [câu hỏi].
Trích nguyên văn đoạn liên quan và ghi số trang trước, rồi mới giải thích.
Nếu tài liệu không trả lời câu này, hãy nói rõ. Đừng bổ sung kiến thức bên ngoài mà không báo cho mình.
```

## Những câu hỏi hay để hiểu sâu

- *“Lập luận yếu nhất trong bài này là gì?”*
- *“Tác giả đang ngầm giả định điều gì mà không nói ra?”*
- *“Nếu phải phản biện bài này, bạn sẽ bắt đầu từ đâu?”*
- *“Phần này liên quan gì tới [điều mình đã học]?”*
- *“Vẽ một sơ đồ thể hiện quan hệ giữa các khái niệm chính.”*

## Lưu ý về tệp

Với PDF tới {{dk:tep.pdf-hinh}}, Claude đọc được cả biểu đồ và hình. PDF dài hơn và các loại tài liệu khác chỉ được đọc phần chữ. Tài liệu có nhiều hình quan trọng thì nên tách thành các tệp PDF nhỏ. Xem bài [[tai-tep-va-hinh-anh]].

> [!warning] Tóm tắt không thay được việc đọc
> Bản tóm tắt bỏ đi sắc thái, điều kiện và ngoại lệ. Với hợp đồng, quy định, đề thi và những thứ bạn phải chịu trách nhiệm, hãy dùng tóm tắt để biết ==cần đọc kỹ chỗ nào==, rồi tự đọc chỗ đó trong bản gốc.

> [!todo]
> Lấy một tài liệu bạn đã trì hoãn đọc. Chạy lần lượt ba prompt ở trên. Ghi lại xem sau 20 phút bạn hiểu được tới đâu.

```trac-nghiem
? Vì sao nên yêu cầu Claude trích nguyên văn trước khi giải thích?
* Để câu trả lời bám vào tài liệu thật và bạn dễ kiểm tra
- Để câu trả lời dài hơn
- Vì Claude không hiểu được nếu không trích
> Trích dẫn buộc câu trả lời neo vào chữ nghĩa có thật trong tài liệu.
? Với một hợp đồng bạn sắp ký, dùng bản tóm tắt của Claude thế nào là đúng?
- Đọc tóm tắt là đủ, không cần đọc hợp đồng
* Dùng tóm tắt để biết điều khoản nào cần đọc kỹ, rồi đọc bản gốc và hỏi người có chuyên môn
- Không nên dùng Claude cho hợp đồng
> Tóm tắt là bản đồ, không phải lãnh thổ. Thứ bạn ký là bản gốc.
```

## Nguồn tham khảo

- [Upload files to Claude](https://support.claude.com/en/articles/8241126-upload-files-to-claude)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (mục tài liệu dài)
