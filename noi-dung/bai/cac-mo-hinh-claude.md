---
tieu-de: Haiku, Sonnet, Opus, Fable: chọn mô hình nào
tom-tat: Claude không chỉ có một “bộ não”. Bài này giúp bạn chọn đúng mô hình và mức suy nghĩ cho từng việc.
thoi-luong: 9
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["mô hình", "model", "haiku", "sonnet", "opus", "fable", "mythos", "effort", "thinking", "chọn mô hình"]
---

> [!success]
> - Kể được bốn mô hình đang dùng và điểm mạnh của từng cái.
> - Biết đổi mô hình và mức effort ở đâu.
> - Có quy tắc đơn giản để chọn, không phải đắn đo mỗi lần.

## Một gia đình, bốn cỡ

“Claude” là tên chung. Bên trong có nhiều **mô hình** với sức mạnh và tốc độ khác nhau. Mô hình càng mạnh thì càng suy luận sâu, nhưng chậm hơn và tốn hạn mức hơn.

```bac
tieu-de: Từ nhanh và tiết kiệm đến sâu và mạnh
truc: Càng sang phải càng mạnh, và càng tốn hạn mức sử dụng
Haiku 5.5 | Trả lời tức thì cho việc đơn giản | Nhanh nhất
Sonnet 5.5 | Cân bằng, dùng hằng ngày | Đa dụng
Opus 5.5 | Việc khó, nhiều bước, giao việc dài | Mạnh
Fable 5.2 | Bài toán khó nhất | Đỉnh
```

```bang-du-kien
ten: mo-hinh
```

> [!info] Về cái tên Mythos
> Bạn có thể nghe nhắc tới Claude Mythos. Đó là phiên bản chỉ cấp cho các tổ chức đã qua chương trình xác minh của Anthropic. Người dùng thông thường dùng Fable, vốn chung nền nhưng có thêm lớp bảo vệ về an ninh mạng và sinh học.

## Đổi mô hình ở đâu

1. Bấm vào **tên mô hình** nằm cạnh nút gửi.
2. Chọn mô hình bạn muốn. Bấm **More models** nếu cần xem thêm.
3. Thay đổi có hiệu lực từ câu trả lời kế tiếp, không cần mở cuộc trò chuyện mới.

Cũng tại đó có mục **Effort**, tức mức công sức Claude bỏ ra cho mỗi câu trả lời:

| Mức effort | Hợp khi nào |
|---|---|
| Low, Medium | Việc thường ngày. Tiết kiệm hạn mức |
| High | Cân bằng tốt nhất giữa chất lượng và tốc độ |
| Extra high | Việc lập trình và giao việc kéo dài |
| Max | Cần lập luận kỹ nhất, chấp nhận chờ lâu |

Effort càng cao thì càng tốn token, tức càng nhanh chạm giới hạn. Mỗi mô hình có một mức được đánh dấu **Default**, và với việc thường ngày thì mức mặc định là đủ.

## Quy tắc chọn cho người mới

```cay
{"tieu-de": "Hôm nay nên chọn mô hình nào?", "bat-dau": "q1", "nut": {
"q1": {"hoi": "Việc của bạn thuộc loại nào?", "chon": [["Hỏi nhanh, việc vặt", "haiku"], ["Việc hằng ngày: viết, tóm tắt, học", "sonnet"], ["Việc khó, nhiều bước", "q2"]]},
"q2": {"hoi": "Bạn đang dùng gói nào?", "chon": [["Free", "free"], ["Pro trở lên", "q3"]]},
"q3": {"hoi": "Bạn đã thử Opus ở mức effort cao mà kết quả vẫn chưa đạt?", "chon": [["Chưa thử", "opus"], ["Thử rồi, vẫn chưa ổn", "fable"]]},
"haiku": {"ket": "Dùng **Haiku**. Nhanh nhất và tốn ít hạn mức nhất, đủ cho câu hỏi ngắn và việc đơn giản."},
"sonnet": {"ket": "Dùng **Sonnet**. Đây là lựa chọn cân bằng cho phần lớn việc hằng ngày."},
"free": {"ket": "Gói Free có **Sonnet** và Haiku. Hãy dùng Sonnet, chia việc khó thành nhiều bước nhỏ và viết prompt thật rõ. Nếu thường xuyên cần hơn thế, đó là dấu hiệu nên cân nhắc gói Pro."},
"opus": {"ket": "Dùng **Opus** và nâng effort lên High. Anthropic khuyên dùng Opus cho phần lớn việc khó, và chỉ chuyển sang Fable khi Opus chưa đủ."},
"fable": {"ket": "Thử **Fable**. Lưu ý Fable tốn hạn mức nhanh hơn hẳn: gói Pro phải trả bằng usage credits, còn Max và Ultra tính vào hạn mức tuần."}
}}
```

## Vài điều dễ gây bối rối

- **Claude tự đổi mô hình giữa chừng.** Với Fable và một số mô hình khác, vài yêu cầu nhạy cảm có thể được một mô hình khác trả lời do lớp bảo vệ. Trang trợ giúp có bài riêng giải thích chuyện này.
- **Mô hình cũ biến mất khỏi danh sách.** Anthropic gỡ dần mô hình cũ khi có mô hình mới. Đây là chuyện bình thường, cứ chuyển sang mô hình cùng dòng mới hơn.
- **Số phiên bản tăng nhanh.** Riêng nửa cuối năm 2026 đã có Opus 5, dòng 5.5 và Fable 5.2. Bạn không cần thuộc, chỉ cần theo dõi trang [[cap-nhat]] của kho này.

> [!todo]
> Hỏi cùng một câu hơi khó, ví dụ *“So sánh ưu nhược điểm của việc thuê nhà và mua nhà trả góp cho người 28 tuổi lương 20 triệu”*, với hai mô hình khác nhau. Ghi lại khác biệt bạn thấy về độ sâu và tốc độ.

```trac-nghiem
? Bạn cần dịch nhanh một tin nhắn ngắn. Mô hình nào hợp lý nhất?
* Haiku, vì nhanh và tiết kiệm hạn mức
- Fable, vì mạnh nhất
- Mô hình nào cũng tốn như nhau
> Việc đơn giản không cần mô hình mạnh. Để dành hạn mức cho việc khó.
? Nâng effort lên Max có tác dụng phụ gì?
- Không có gì, nên luôn bật
* Câu trả lời chậm hơn và tốn hạn mức hơn
- Claude sẽ trả lời ngắn hơn
> Effort cao nghĩa là Claude dùng nhiều token hơn để suy nghĩ, nên chậm và tốn hơn.
```

## Nguồn tham khảo

- [Models overview](https://platform.claude.com/docs/en/models/overview), tài liệu nền tảng Claude
- [Change the model, effort, and thinking settings](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings)
- [Claude Fable models on your plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)
- [Introducing Claude Fable 5.2 and Claude Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2), Anthropic, 09/11/2026
- [Why Claude switched models in your conversation with Fable models](https://support.claude.com/en/articles/15363606-why-claude-switched-models-in-your-conversation-with-fable-models)
