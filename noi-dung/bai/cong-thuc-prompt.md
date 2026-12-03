---
tieu-de: Công thức prompt 5 phần
tom-tat: Một khung đơn giản để viết lời nhờ đầy đủ, kèm xưởng ráp prompt để bạn tập ngay trên trang.
thoi-luong: 10
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["prompt", "công thức", "vai trò", "bối cảnh", "nhiệm vụ", "định dạng", "ví dụ", "mẫu prompt"]
---

> [!success]
> - Thuộc năm phần của một prompt tốt.
> - Tự ráp được prompt cho việc của mình.
> - Biết khi nào không cần dùng đủ cả năm phần.

## Năm phần

| Phần | Trả lời câu hỏi | Ví dụ |
|---|---|---|
| **1. Vai trò** | Claude nên đứng ở vị trí của ai? | “Bạn là giáo viên tiếng Anh cho người đi làm.” |
| **2. Bối cảnh** | Chuyện gì đang diễn ra, ai sẽ đọc? | “Mình mất gốc, mỗi ngày chỉ có 20 phút.” |
| **3. Việc cần làm** | Chính xác thì cần gì? | “Lập kế hoạch học 4 tuần để giao tiếp cơ bản.” |
| **4. Định dạng** | Kết quả trông ra sao? | “Bảng theo tuần, mỗi ngày một dòng.” |
| **5. Ví dụ và lưu ý** | Mẫu nào nên theo, điều gì cần tránh? | “Tránh từ vựng học thuật.” |

Chỉ một câu về vai trò cũng đủ để Claude chỉnh giọng điệu và cách tiếp cận. Tuy vậy, phần quan trọng nhất luôn là ==bối cảnh và việc cần làm==.

## Tự ráp thử

```cong-cu
ten: dung-prompt
```

## Một prompt hoàn chỉnh trông thế nào

```prompt
tieu-de: Kế hoạch học tiếng Anh cho người bận
khi-dung: Đổi các phần trong ngoặc vuông để dùng cho bất kỳ kỹ năng nào bạn muốn học.
---
Bạn là giáo viên [tiếng Anh] chuyên dạy người đi làm.

Bối cảnh: Mình [28 tuổi, làm kế toán, mất gốc]. Mỗi ngày mình chỉ có [20 phút], thường vào buổi tối. Mục tiêu là [giao tiếp cơ bản khi đi du lịch] sau [4 tuần].

Việc cần làm: Lập kế hoạch học cho mình.

Định dạng: Một bảng theo tuần. Mỗi ngày một dòng gồm: việc cần làm, thời lượng, cách tự kiểm tra.

Lưu ý: Ưu tiên nghe và nói. Không yêu cầu mua sách hay ứng dụng trả phí.
```

## Không phải lúc nào cũng cần đủ năm phần

```bac
tieu-de: Việc càng quan trọng, prompt càng nên đầy đủ
truc: Đừng viết prompt 10 dòng cho một câu hỏi 10 giây
Hỏi nhanh | “Từ đồng nghĩa với ‘quan trọng’?” Chỉ cần nêu việc | 1 phần
Việc thường ngày | Thêm bối cảnh và định dạng | 3 phần
Việc quan trọng | Đủ năm phần, có ví dụ mẫu | 5 phần
```

> [!tip] Thứ tự cũng có ích
> Khi bạn dán tài liệu dài, hãy đặt ==tài liệu ở trên, câu hỏi ở cuối==. Tài liệu của Anthropic cho biết cách sắp xếp này giúp câu trả lời tốt hơn rõ rệt với đầu vào dài.

> [!todo]
> Dùng xưởng ráp prompt ở trên cho một việc thật của bạn trong tuần này. Bấm “Chép prompt”, dán vào Claude và xem kết quả.

```trac-nghiem
? Trong năm phần, hai phần nào quan trọng nhất?
- Vai trò và định dạng
* Bối cảnh và việc cần làm
- Ví dụ và vai trò
> Thiếu bối cảnh và việc cần làm, Claude buộc phải đoán. Các phần còn lại giúp tinh chỉnh.
? Bạn dán một báo cáo dài 20 trang kèm câu hỏi. Nên đặt câu hỏi ở đâu?
- Ở đầu, trước báo cáo
* Ở cuối, sau báo cáo
- Ở giữa báo cáo
> Tài liệu dài nên nằm trên, câu hỏi và yêu cầu nằm cuối.
```

## Nguồn tham khảo

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), tài liệu nền tảng Claude
- [Get started with Claude](https://support.claude.com/en/articles/8114491-get-started-with-claude)
