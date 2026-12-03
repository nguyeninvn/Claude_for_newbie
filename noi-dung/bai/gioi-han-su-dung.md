---
tieu-de: Giới hạn sử dụng và mẹo dùng tiết kiệm
tom-tat: Vì sao bạn gặp thông báo hết lượt, giới hạn được tính ra sao, và mười thói quen giúp hạn mức đi xa hơn.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["giới hạn", "hạn mức", "hết lượt", "usage limit", "phiên 5 giờ", "tuần", "tiết kiệm", "usage credits"]
---

> [!success]
> - Hiểu hai loại giới hạn: theo phiên và theo tuần.
> - Biết thứ gì ngốn hạn mức nhanh nhất.
> - Có mười thói quen dùng tiết kiệm.

## Hai loại giới hạn

| Loại | Cách tính |
|---|---|
| **Theo phiên** | Một cửa sổ 5 giờ, bắt đầu từ tin nhắn đầu tiên và được đặt lại sau đó 5 giờ |
| **Theo tuần** | Đặt lại mỗi tuần một lần, áp dụng chung cho mọi mô hình. Một số gói có thêm giới hạn tuần riêng cho Fable |

Claude trên web, Claude Desktop và Claude Code ==dùng chung một hạn mức==. Tài khoản Ultra đã xác minh không có giới hạn theo phiên 5 giờ.

Xem mức đang dùng tại **Settings**, mục **Usage**: thời gian còn lại của phiên và ngày đặt lại giới hạn tuần.

## Thứ gì ngốn hạn mức

```bac
tieu-de: Từ nhẹ tới nặng: kiểu dùng nào tốn hạn mức hơn
truc: Thứ tự dựa trên các yếu tố trang trợ giúp nêu ra. Sơ đồ không thể hiện con số đo.
Câu hỏi ngắn, mô hình nhẹ | Ít tốn nhất | Nhẹ
Trò chuyện dài, nhiều tệp | Mỗi lượt xử lý lại cả cuộc trò chuyện | Vừa
Mô hình mạnh, effort cao | Nghĩ càng lâu càng tốn | Nặng hơn
Research, tạo tệp, nhiều công cụ | Rất nhiều bước phía sau | Nặng
Việc tự hành kéo dài | Ví dụ một phiên Claude Code dài | Nặng nhất
```

## Khi chạm giới hạn

```cay
{"tieu-de": "Hết lượt rồi, làm gì bây giờ?", "bat-dau": "q1", "nut": {
"q1": {"hoi": "Bạn gặp giới hạn nào?", "chon": [["Cuộc trò chuyện quá dài", "dai"], ["Hết hạn mức sử dụng", "q2"]]},
"q2": {"hoi": "Việc có gấp không?", "chon": [["Không gấp", "cho"], ["Gấp, cần làm tiếp ngay", "q3"]]},
"q3": {"hoi": "Chuyện này có xảy ra thường xuyên không?", "chon": [["Hiếm khi", "credits"], ["Gần như mỗi tuần", "nang"]]},
"dai": {"ket": "Mở **cuộc trò chuyện mới** và dán bản tóm tắt những điều đã thống nhất. Việc dài hơi thì chuyển vào một Project."},
"cho": {"ket": "**Chờ** tới lúc đặt lại. Xem thời điểm tại Settings, mục Usage. Trong lúc chờ, hãy soạn sẵn lời nhờ cho đầy đủ."},
"credits": {"ket": "Bật **usage credits** để trả thêm theo lượng dùng và làm tiếp ngay, thay vì nâng hẳn gói."},
"nang": {"ket": "Trước hết thử mười thói quen tiết kiệm bên dưới trong một tuần. Nếu vẫn thiếu thì cân nhắc **nâng gói**. Hạn mức mới có hiệu lực ngay."}
}}
```

## Mười thói quen tiết kiệm

1. **Nghĩ trước khi gõ**: gom đủ thông tin rồi mới gửi.
2. **Gộp câu hỏi liên quan** vào một tin nhắn thay vì gửi lắt nhắt.
3. **Nói cụ thể** ngay từ đầu để khỏi mất lượt hỏi lại.
4. **Mở cuộc trò chuyện mới** khi đổi chủ đề. Cuộc trò chuyện càng dài, mỗi lượt càng tốn.
5. **Dùng Project cho tài liệu dùng nhiều lần**. Nội dung được lưu đệm sẽ tính nhẹ hơn khi dùng lại.
6. **Chọn mô hình vừa sức việc**: Haiku hoặc Sonnet cho việc thường, để dành Opus và Fable cho việc khó.
7. **Hạ effort** cho việc đơn giản.
8. **Đọc lại prompt** trước khi gửi, một lỗi nhỏ có thể tốn cả một lượt.
9. **Dùng trí nhớ và tìm lại hội thoại** thay vì giải thích lại từ đầu.
10. **Để dành việc nặng**: Research và giao việc dài cho những thứ thật sự đáng.

> [!info]
> Anthropic có thể điều chỉnh giới hạn theo tình hình hệ thống, nên những con số bạn thấy không cố định mãi. Con số chính xác cho gói của bạn luôn nằm ở trang Usage và trang giá chính thức.

> [!todo]
> Mở Settings, mục Usage và xem tuần này bạn đã dùng bao nhiêu. Chọn 3 thói quen trong danh sách và áp dụng trong một tuần.

```trac-nghiem
? Dùng Claude Code có ảnh hưởng tới hạn mức của ứng dụng Claude không?
* Có, chúng dùng chung một hạn mức
- Không, mỗi thứ một hạn mức riêng
- Chỉ ảnh hưởng ở gói Free
> Claude trên web, Claude Desktop và Claude Code cùng rút từ một hạn mức.
? Vì sao cuộc trò chuyện dài lại tốn hạn mức hơn?
- Vì Claude tính phí theo số ngày
* Vì mỗi lượt mới, Claude phải xử lý lại toàn bộ ngữ cảnh đã có
- Vì cuộc trò chuyện dài dùng mô hình đắt hơn
> Ngữ cảnh càng lớn, mỗi lượt càng nhiều token phải xử lý.
```

## Nguồn tham khảo

- [How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)
- [Usage limit best practices](https://support.claude.com/en/articles/9797557-usage-limit-best-practices)
- [Claude Fable models on your plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)
- [Buy usage bundles](https://support.claude.com/en/articles/14246112-buy-usage-bundles)
- [What is a limit reset?](https://support.claude.com/en/articles/17007452-what-is-a-limit-reset)
