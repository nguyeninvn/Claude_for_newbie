---
tieu-de: Free, Pro, Max, Ultra: chọn gói nào
tom-tat: Mỗi gói cho bạn những gì, khác nhau ở đâu, và cách tự quyết định mà không tốn tiền oan.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["gói", "giá", "free", "pro", "max", "ultra", "team", "enterprise", "trả phí", "miễn phí", "usage credits"]
---

> [!success]
> - Nắm được bốn gói cá nhân và hai gói cho nhóm.
> - Biết gói Free đã có những gì để bắt đầu học ngay.
> - Biết các dấu hiệu cho thấy đã đến lúc nâng cấp.

## Bắt đầu bằng gói Free là đủ

Bạn không cần trả tiền để học phần lớn kho tư liệu này. Gói Free đã có trò chuyện, tải tệp, tìm web, trí nhớ, kết nối ứng dụng, và cả Artifacts để tạo tài liệu, slide, bản thiết kế.

Hai điều kiện để dùng Claude: bạn ở nơi Claude được hỗ trợ (Việt Nam có trong danh sách) và đủ {{dk:tuoi.toi-thieu}} tuổi.

```bang-du-kien
ten: goi-ca-nhan
```

```do
tieu-de: Mức dùng tương đối giữa các gói trả phí
Pro | 10 | Mốc 1 lần
Max | 50 | Gấp 5 lần Pro
Ultra | 100 | Gấp 10 lần Pro theo tuần
ghi-chu: Gói Free có giới hạn thấp hơn Pro. Anthropic không công bố bội số cụ thể.
```

## Trả phí thì được thêm gì

```bang-du-kien
ten: tinh-nang-theo-goi
```

Nói gọn, gói trả phí mở ra ba nhóm khả năng:

1. **Dùng nhiều hơn** và dùng được mô hình mạnh hơn (Opus, Fable).
2. **Nghiên cứu sâu** với Research và tìm lại các cuộc trò chuyện cũ.
3. **Giao việc**: để Claude tự làm việc dài, chạy theo lịch, thao tác trên trình duyệt, trong Excel, Word, PowerPoint.

> [!info] Usage credits là gì
> Khi hết hạn mức của gói, bạn có thể bật **usage credits** để trả thêm theo lượng dùng và làm việc tiếp, thay vì phải chờ. Đây cũng là cách người dùng gói Pro dùng mô hình Fable.

## Gói nào hợp với bạn

```cay
{"tieu-de": "Gợi ý chọn gói (chỉ để tham khảo)", "bat-dau": "q1", "nut": {
"q1": {"hoi": "Bạn dùng một mình hay cùng nhóm làm việc?", "chon": [["Một mình", "q2"], ["Cùng nhóm, cần quản lý chung", "team"]]},
"q2": {"hoi": "Bạn mới làm quen, mỗi ngày hỏi vài câu?", "chon": [["Đúng vậy", "free"], ["Không, mình dùng thường xuyên", "q3"]]},
"q3": {"hoi": "Bạn có cần ít nhất một trong các thứ sau: Research, giao việc dài, Claude in Chrome, Claude Code, mô hình Opus?", "chon": [["Có", "q4"], ["Chưa cần", "free2"]]},
"q4": {"hoi": "Bạn đã dùng Pro mà vẫn thường xuyên chạm giới hạn?", "chon": [["Chưa dùng Pro, hoặc chưa chạm", "pro"], ["Có, chạm suốt", "max"]]},
"free": {"ket": "Ở lại **Free**. Học hết Phần 1 đến Phần 3 của kho này trước, bạn sẽ biết rõ mình cần gì."},
"free2": {"ket": "**Free** vẫn ổn. Dấu hiệu nên nâng cấp: bạn hay gặp thông báo hết lượt, hoặc bắt đầu cần Research và giao việc."},
"pro": {"ket": "**Pro** là điểm bắt đầu hợp lý của gói trả phí. Trả theo tháng trước để thử, rồi mới tính chuyện trả theo năm."},
"max": {"ket": "Cân nhắc **Max** (gấp 5 lần Pro). Trước khi nâng, hãy thử các mẹo ở bài [[gioi-han-su-dung]], nhiều người dùng tiết kiệm hơn hẳn sau đó."},
"team": {"ket": "Xem gói **Team** (từ 2 người). Điểm đáng giá là quản trị tập trung và mặc định không dùng nội dung của nhóm để huấn luyện mô hình."}
}}
```

> [!warning]
> Giá và quyền lợi thay đổi khá thường xuyên. Trước khi thanh toán, hãy xem trang giá chính thức. Kho này không nhận hoa hồng và không khuyên bạn mua gói nào.

## Gói cho nhóm và tổ chức

```bang-du-kien
ten: goi-nhom
```

## Vài câu hỏi hay gặp

- **Thanh toán thế nào?** Gói cá nhân trả bằng thẻ. Pro có lựa chọn trả theo tháng hoặc theo năm, Max và Ultra trả theo tháng.
- **Giới hạn tính ra sao?** Gói trả phí có giới hạn theo phiên 5 giờ và theo tuần. Claude trên web, Claude Desktop và Claude Code dùng chung một hạn mức. Xem bài [[gioi-han-su-dung]].
- **Dữ liệu của tôi có dùng để huấn luyện không?** Với gói cá nhân, bạn tự bật tắt trong phần cài đặt quyền riêng tư. Xem bài [[quyen-rieng-tu]].
- **Có tặng gói cho người khác được không?** Có, Claude hỗ trợ mua gói làm quà tặng.

```trac-nghiem
? Tính năng nào KHÔNG có ở gói Free?
- Tải tệp lên và tìm web
- Tạo tài liệu bằng Claude Docs
* Research (nghiên cứu sâu)
> Research cần gói trả phí. Tải tệp, tìm web và các artifact Docs, Slides, Design đều có ở gói Free.
? Người dùng gói Pro muốn dùng mô hình Fable thì sao?
- Không có cách nào
* Dùng được, nhưng trả riêng bằng usage credits
- Dùng thoải mái, không tính gì thêm
> Ở gói Pro, Fable không nằm trong hạn mức của gói. Max và Ultra thì có, tối đa một nửa hạn mức tuần.
```

## Nguồn tham khảo

- [Bảng giá và so sánh gói](https://claude.com/pricing), trang chính thức của Claude
- [Where can I access Claude?](https://support.claude.com/en/articles/8461763-where-can-i-access-claude)
- [How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)
- [How to gift a Claude subscription](https://support.claude.com/en/articles/12938627-how-to-gift-a-claude-subscription)
