---
tieu-de: Làm bài thuyết trình
tom-tat: Bắt đầu từ câu chuyện, không bắt đầu từ slide. Claude giúp dựng mạch, dựng slide và cả tập nói.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["thuyết trình", "slide", "powerpoint", "trình chiếu", "claude slides", "bài nói", "pitch"]
---

> [!success]
> - Dựng được mạch truyện trước khi làm slide.
> - Tạo được bộ slide bằng Claude và xuất ra PowerPoint.
> - Biết tập nói và chuẩn bị câu hỏi khó.

## Mạch truyện trước, slide sau

```luong
tieu-de: Bốn bước từ ý tưởng tới bài nói
Một câu chốt | Nếu người nghe chỉ nhớ một điều, đó là gì
Mạch truyện | Mỗi slide một ý, tiêu đề là một câu khẳng định
Dựng slide | Claude Slides hoặc tệp PowerPoint
Tập nói | Lời dẫn, câu hỏi khó, canh thời gian
```

```prompt
tieu-de: Mạch truyện cho bài thuyết trình
---
Mình sẽ trình bày [chủ đề] cho [người nghe] trong [10 phút]. Họ đang [quan tâm / hoài nghi / chưa biết gì] về việc này.
Sau bài nói, mình muốn họ [quyết định / hành động gì].
Hãy đề xuất mạch truyện gồm [8] slide. Mỗi slide ghi: tiêu đề là một câu khẳng định, một ý chính, loại hình minh họa nên dùng (biểu đồ, ảnh, sơ đồ, chỉ có chữ).
Chưa dựng slide. Mình duyệt mạch truyện trước.
```

## Dựng slide

Có ba đường, tùy bạn cần gì:

| Đường | Khi nào chọn | Gói |
|---|---|---|
| **Claude Slides** (artifact) | Muốn sửa tiếp cùng Claude, chia sẻ bằng đường dẫn | Mọi gói |
| **Tệp PowerPoint** | Cần đúng tệp .pptx để gửi hoặc nộp | Mọi gói |
| **Claude for PowerPoint** | Phải dùng đúng mẫu slide của công ty | Gói trả phí |

Claude Slides xuất ra được PowerPoint, PDF hoặc Google Slides, nên bạn có thể bắt đầu bằng artifact rồi xuất tệp sau.

```prompt
tieu-de: Dựng bộ slide từ mạch truyện đã duyệt
---
Dựa trên mạch truyện đã thống nhất, hãy làm bộ slide.
Mỗi slide tối đa 25 chữ ngoài tiêu đề. Số liệu trình bày bằng biểu đồ thay vì bảng dài.
Thêm lời dẫn cho từng slide, mỗi slide khoảng 60 chữ, viết theo giọng nói tự nhiên của mình.
Slide cuối nêu rõ điều mình đề nghị người nghe quyết định.
```

## Tập nói

```prompt
tieu-de: Chuẩn bị cho phần hỏi đáp
---
Hãy đóng vai [giám đốc tài chính hay hoài nghi] vừa nghe xong bài này.
Đặt cho mình 7 câu hỏi khó nhất, xếp từ dễ tới khó. Sau mỗi câu trả lời của mình, nhận xét ngắn: đã thuyết phục chưa, thiếu con số nào.
```

Bạn cũng có thể dùng chế độ giọng nói để nói thử từng slide và nhờ Claude nhận xét về độ rõ ràng và thời lượng. Xem bài [[giong-noi]].

> [!tip] Ba lỗi slide Claude có thể giúp soát
> Nhờ Claude soát: slide nào có hơn một ý, tiêu đề nào chỉ là nhãn chứ chưa phải câu khẳng định, và con số nào xuất hiện mà không có nguồn.

> [!todo]
> Lấy một chủ đề bạn sắp phải trình bày. Chạy prompt mạch truyện, chỉnh tới khi ưng, rồi mới nhờ dựng slide.

```trac-nghiem
? Vì sao nên duyệt mạch truyện trước khi dựng slide?
* Vì đổi thứ tự ý trên dàn ý nhanh hơn nhiều so với sửa cả bộ slide
- Vì Claude không dựng được slide nếu thiếu dàn ý
- Vì slide không quan trọng
> Mạch truyện là xương sống. Slide đẹp trên một mạch sai vẫn là bài nói thất bại.
? Bạn bắt buộc phải dùng mẫu slide của công ty. Đường nào hợp nhất?
- Claude Slides
* Claude for PowerPoint, vì nó giữ đúng mẫu có sẵn của bạn
- Ảnh chụp màn hình
> Tiện ích trong PowerPoint làm việc trên tệp và mẫu sẵn có.
```

## Nguồn tham khảo

- [What are artifacts and how do I use them?](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them) (Claude Slides và định dạng xuất)
- [Claude for Microsoft 365](https://claude.com/claude-for-excel)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
