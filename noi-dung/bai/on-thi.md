---
tieu-de: Ôn thi: kế hoạch, thẻ ghi nhớ và đề tự luyện
tom-tat: Biến đề cương thành kế hoạch ôn, biến ghi chép thành thẻ ghi nhớ và đề thi thử. Claude lo phần chuẩn bị, bạn lo phần học.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["ôn thi", "thi cử", "flashcard", "thẻ ghi nhớ", "đề thi thử", "kế hoạch ôn tập", "trắc nghiệm"]
---

> [!success]
> - Lập được kế hoạch ôn thi có thể theo dõi.
> - Tạo thẻ ghi nhớ và đề tự luyện từ tài liệu của chính mình.
> - Biết dùng “sổ lỗi sai” để ôn đúng chỗ yếu.

## Dây chuyền ôn thi

```luong
tieu-de: Từ đề cương tới ngày thi
vong: Sai ở đâu, ôn lại ở đó
Lập kế hoạch | Chia đề cương theo ngày, có ngày nghỉ và ngày thi thử
Học và tự giảng lại | Mỗi chủ đề một buổi, dùng kiểu gia sư
Thẻ ghi nhớ | Cho những thứ phải thuộc
Đề tự luyện | Làm trong điều kiện giống thi thật
Sổ lỗi sai | Ghi lại câu sai và lý do sai
```

Nên tạo một Project cho kỳ thi, đưa đề cương, ghi chép và đề cũ vào làm kho kiến thức. Xem bài [[projects]].

```prompt
tieu-de: Kế hoạch ôn thi theo ngày
khi-dung: Đính kèm đề cương. Nhờ tạo dưới dạng doc hoặc bảng tính để tiện đánh dấu.
---
Mình thi môn [tên môn] vào ngày [ngày thi]. Hôm nay là [ngày]. Mỗi ngày mình học được [2 tiếng], riêng [Chủ nhật] nghỉ.
Dựa trên đề cương đính kèm, hãy lập kế hoạch ôn dạng bảng: ngày, chủ đề, việc cần làm cụ thể, cách tự kiểm tra, ô đánh dấu đã xong.
Dành 2 buổi cuối cho thi thử và 1 buổi ôn lại lỗi sai. Chủ đề nào mình ghi là yếu thì xếp sớm hơn và lặp lại lần hai. Chủ đề yếu của mình: [liệt kê].
```

```prompt
tieu-de: Thẻ ghi nhớ từ ghi chép của mình
---
Từ phần ghi chép dưới đây, hãy tạo [30] thẻ ghi nhớ dạng bảng 2 cột: mặt trước là câu hỏi, mặt sau là câu trả lời.
Mỗi thẻ chỉ hỏi một ý. Ưu tiên câu hỏi “vì sao” và “so sánh” hơn câu hỏi thuộc lòng định nghĩa.
Chỉ dùng thông tin có trong ghi chép. Chỗ nào ghi chép không rõ thì đánh dấu để mình kiểm tra lại.

[dán ghi chép]
```

```prompt
tieu-de: Đề tự luyện và chấm bài
---
Dựa trên tài liệu trong dự án, hãy ra một đề [20 câu trắc nghiệm và 2 câu tự luận] giống cấu trúc đề thi [tên kỳ thi].
Đưa từng phần một. Chỉ chấm sau khi mình nộp cả phần.
Khi chấm: với mỗi câu sai, giải thích vì sao sai, kiến thức nào còn hổng, và thêm câu đó vào một danh sách “sổ lỗi sai”.
```

## Biến bài ôn thành trò chơi

Bạn có thể nhờ Claude dựng một trang trắc nghiệm tương tác ngay trong cuộc trò chuyện: *“Tạo một trang trắc nghiệm tương tác 15 câu về chương 3, có đếm điểm và giải thích sau mỗi câu.”* Đây là một artifact, mở lại và chia sẻ cho bạn học được.

> [!warning]
> Đề do Claude ra có thể có câu sai hoặc đáp án sai, nhất là khi không có tài liệu gốc. Luôn đưa tài liệu của bạn vào và đối chiếu những câu bạn thấy lạ.

> [!todo]
> Lấy ghi chép của một buổi học gần đây, tạo 10 thẻ ghi nhớ bằng prompt ở trên, và tự kiểm tra ngay tối nay.

```trac-nghiem
? “Sổ lỗi sai” dùng để làm gì?
- Ghi lại lỗi của Claude
* Ghi lại câu mình làm sai và lý do, để ôn đúng chỗ yếu
- Ghi lại số lần ôn thi
> Ôn lại chính những gì mình sai hiệu quả hơn nhiều so với ôn đều mọi thứ.
? Vì sao nên đưa tài liệu của mình vào khi nhờ Claude ra đề?
* Để đề bám sát nội dung mình học và giảm câu hỏi sai
- Để Claude chạy nhanh hơn
- Vì Claude không ra đề được nếu thiếu tệp
> Không có tài liệu, Claude dựa vào kiến thức chung, dễ lệch chương trình và dễ sai chi tiết.
```

## Nguồn tham khảo

- [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects)
- [What are artifacts and how do I use them?](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them)
- [Claude Academy](https://academy.claude.com/), khóa AI Fluency cho học sinh, sinh viên
