---
tieu-de: Viết luận và nghiên cứu một cách liêm chính
tom-tat: Dùng Claude để nghĩ tốt hơn và viết tốt hơn, mà bài vẫn là của bạn. Ranh giới nằm ở đâu và làm sao để không bước qua.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["liêm chính học thuật", "đạo văn", "viết luận", "luận văn", "tiểu luận", "trích dẫn", "nghiên cứu", "quy định của trường"]
---

> [!success]
> - Phân biệt được “nhờ giúp” và “nhờ làm hộ”.
> - Có quy trình viết luận trong đó phần suy nghĩ là của bạn.
> - Biết kiểm tra trích dẫn để không dính nguồn bịa.

## Quy tắc đầu tiên: theo quy định của nơi bạn học

Mỗi trường, mỗi thầy cô, mỗi tạp chí có quy định riêng về việc dùng AI. Có nơi cấm hẳn, có nơi cho phép nếu khai báo. Hãy ==hỏi trước khi dùng==, và khi được phép thì ghi rõ bạn đã dùng AI vào việc gì.

## Nên và không nên

| Nên | Không nên |
|---|---|
| Nhờ gợi hướng tiếp cận, phản biện ý tưởng | Nhờ viết cả bài rồi nộp như của mình |
| Nhờ nhận xét dàn ý và bản nháp bạn tự viết | Nhờ “viết lại cho khác đi” để né công cụ phát hiện |
| Nhờ giải thích một bài báo khó | Trích một nguồn Claude đưa ra mà chưa mở ra đọc |
| Nhờ soát chính tả, ngữ pháp, độ mạch lạc | Bịa số liệu hoặc nhờ Claude “điền số cho hợp lý” |
| Nhờ định dạng danh mục tài liệu tham khảo | Giấu việc dùng AI khi quy định yêu cầu khai báo |

## Quy trình giữ bài là của bạn

```luong
tieu-de: Bạn nghĩ và viết, Claude hỏi và soát
Tự nghĩ luận điểm | Nhờ Claude phản biện, không nhờ nghĩ hộ
Tự lập dàn ý | Nhờ chỉ ra lỗ hổng lập luận
Tự viết bản nháp | Bằng giọng và từ ngữ của bạn
Nhờ nhận xét | Theo tiêu chí chấm, không nhờ viết lại
Tự sửa | Bạn quyết định nhận góp ý nào
```

```prompt
tieu-de: Nhờ phản biện luận điểm
---
Luận điểm của mình cho bài tiểu luận [môn học] là: [viết luận điểm].
Đừng viết bài hộ mình. Hãy đóng vai một giảng viên khó tính:
1. Nêu 3 phản bác mạnh nhất với luận điểm này.
2. Chỉ ra loại bằng chứng mình cần tìm để bảo vệ nó.
3. Gợi ý cách thu hẹp luận điểm cho vừa với một bài [2000 chữ].
```

```prompt
tieu-de: Nhận xét bản nháp theo tiêu chí chấm
---
Đây là bản nháp mình tự viết và bảng tiêu chí chấm của giảng viên.
Hãy nhận xét theo từng tiêu chí: điểm đạt, điểm chưa đạt, và một câu hỏi gợi ý để mình tự sửa.
Không viết lại câu nào hộ mình. Nếu thấy một đoạn lập luận lỏng, hãy chỉ ra và hỏi mình muốn nói gì.

<tieu_chi>
[dán tiêu chí]
</tieu_chi>
<ban_nhap>
[dán bản nháp]
</ban_nhap>
```

## Trích dẫn: chỗ dễ ngã nhất

Claude có thể đưa ra tên bài báo, tác giả, năm xuất bản nghe rất thật nhưng ==không tồn tại==. Quy tắc cứng:

1. Không đưa vào bài bất kỳ nguồn nào bạn chưa tự mở ra và đọc.
2. Khi cần tìm tài liệu, dùng Research hoặc tìm web để có đường dẫn thật, rồi mở từng đường dẫn.
3. Dùng Claude để ==định dạng== danh mục tham khảo, không dùng để ==tạo ra== danh mục đó.

Xem thêm bài [[khi-claude-sai]] và [[tim-web-va-nghien-cuu]].

> [!important]
> Một phép thử đơn giản: nếu thầy cô hỏi “em giải thích đoạn này xem”, bạn có trả lời được bằng lời của mình không? Nếu có, bài là của bạn.

> [!todo]
> Tìm đọc quy định về việc dùng AI của trường hoặc môn học bạn đang theo. Nếu chưa có, hãy hỏi thẳng giảng viên trước bài tập tới.

```trac-nghiem
? Việc nào phù hợp với liêm chính học thuật (khi trường cho phép dùng AI)?
- Nhờ Claude viết bài rồi sửa vài từ
* Tự viết bản nháp, nhờ Claude nhận xét theo tiêu chí chấm, rồi tự sửa
- Nhờ Claude tạo danh mục tài liệu tham khảo cho đủ số lượng
> Phần suy nghĩ và câu chữ là của bạn. Claude đóng vai người đọc phản biện.
? Claude gợi ý một bài báo rất hợp với đề tài. Bước tiếp theo là gì?
- Đưa ngay vào danh mục tham khảo
* Tìm và mở bài báo đó ra đọc, không tìm thấy thì không dùng
- Hỏi Claude xem bài báo có thật không
> Nguồn chưa tự mở ra đọc thì chưa được trích. Hỏi lại Claude không phải là kiểm chứng.
```

## Nguồn tham khảo

- [Claude Academy](https://academy.claude.com/), các khóa AI Fluency cho sinh viên và nhà giáo
- [Use research on Claude](https://support.claude.com/en/articles/11088861-use-research-on-claude)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
