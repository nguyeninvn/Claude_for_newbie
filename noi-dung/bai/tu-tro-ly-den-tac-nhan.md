---
tieu-de: Từ “trả lời” đến “làm việc”: Claude như một tác nhân
tom-tat: Claude không chỉ đáp lời. Nó có thể tự lập kế hoạch, dùng công cụ và trả về sản phẩm hoàn chỉnh. Bài này cho bạn bức tranh chung.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["agent", "tác nhân", "cowork", "giao việc", "task", "tự động", "claude duet", "nhiều bước"]
---

> [!success]
> - Hiểu “tác nhân” (agent) khác trò chuyện thường ở đâu.
> - Biết chuyện gì đã thay đổi khi Cowork và chat hợp nhất.
> - Biết những gì mình có thể giao cho Claude ngay hôm nay.

## Hai kiểu làm việc

| | Trả lời | Làm việc |
|---|---|---|
| Bạn đưa | Một câu hỏi | Một mục tiêu |
| Claude làm | Soạn câu trả lời từ những gì đã biết | Tự lập kế hoạch, dùng công cụ qua nhiều bước |
| Thời gian | Vài giây | Vài phút tới lâu hơn |
| Bạn nhận | Chữ trong khung chat | Tệp, tài liệu, bảng tính, báo cáo hoàn chỉnh |

Khi Claude tự đi qua nhiều bước để đạt mục tiêu, người ta gọi nó là một **tác nhân** (agent).

```luong
tieu-de: Vòng lặp của một tác nhân
vong: Lặp lại bước 2 tới 4 cho tới khi xong việc
Nhận mục tiêu | “Tổng hợp chi phí quý 3 từ thư mục hóa đơn thành một bảng tính”
Lập kế hoạch | Chia việc thành các bước
Hành động | Tìm web, đọc tệp, chạy mã, dùng ứng dụng đã kết nối
Xem kết quả | Đúng chưa, thiếu gì, bước tiếp là gì
Giao sản phẩm | Tệp hoàn chỉnh kèm tóm tắt việc đã làm
```

## Cowork và chat nay là một

Trước tháng 9/2026, khả năng “làm việc” nằm trong một chế độ riêng tên là Claude Cowork. Từ ngày 16/09/2026, Anthropic gộp hai thứ làm một: bạn ==không phải chọn chế độ== nữa. Bạn mô tả điều mình cần, Claude tự quyết định trả lời ngay hay bắt tay vào một việc dài.

> [!info] Tài khoản của bạn đã có chưa
> Trải nghiệm mới được mở dần cho các gói Pro, Max, Ultra. Với Team và Enterprise, quản trị viên phải bật. Nếu ô nhập của bạn vẫn hiện hai lựa chọn riêng “Chat” và “Cowork” thì tài khoản chưa được chuyển. Bạn không cần làm gì, chỉ cần chờ.

## Bạn giao được những gì

```trung-tam
tieu-de: Trong mọi cuộc trò chuyện, Claude có thể
tam: Một việc được giao
Làm trọn việc | Tự tìm web, đọc tệp, chạy mã, ráp kết quả
Chạy trên đám mây | Gập máy, việc vẫn chạy
Trả về tệp | Tài liệu, bảng tính có công thức, bài trình chiếu
Dùng ứng dụng | Gmail, Drive, Microsoft 365, Slack
Làm việc trên máy bạn | Thư mục, trình duyệt, màn hình (cần Claude Desktop)
Chạy theo lịch | Mỗi sáng, mỗi tuần, tự động
```

Giao việc và đặt lịch là tính năng của các gói trả phí. Các bài tiếp theo trong phần này đi vào từng khả năng.

## Cái giá của sự tự động

- **Tốn hạn mức hơn.** Một việc nhiều bước dùng nhiều hơn hẳn một câu hỏi nhanh. Xem mức dùng ở **Settings**, mục **Usage**.
- **Cần giao việc rõ hơn.** Bạn không ngồi cạnh để sửa từng câu, nên lời giao việc phải đủ ý. Xem bài [[giao-viec-tron-goi]].
- **Cần hiểu rủi ro.** Quyền hành động càng lớn, sai sót càng có hậu quả thật. Xem bài [[an-toan-khi-giao-viec]].

> [!info] Claude Duet: một hướng thử nghiệm
> Claude Duet là ứng dụng riêng đang ở giai đoạn research preview, trong đó Claude chủ động hơn: mỗi sáng xem thư và lịch của bạn rồi gửi cập nhật, nhắc các việc bị bỏ quên, và hỏi trước khi gửi tin, thanh toán hay xóa bất cứ thứ gì. Hiện Duet chỉ mở theo danh sách chờ cho gói Pro, Max, Ultra tại Mỹ, Ấn Độ, Indonesia, Brazil và Nhật Bản, chưa có ở Việt Nam.

> [!todo]
> Nghĩ ra 3 việc bạn làm hằng tuần mà mỗi việc mất hơn 30 phút và làm theo cùng một cách. Đó là những ứng viên đầu tiên để giao cho Claude. Ghi lại, bạn sẽ dùng ở bài sau.

```trac-nghiem
? Điểm khác cốt lõi giữa “trả lời” và “làm việc” là gì?
- Làm việc dùng mô hình khác
* Khi làm việc, Claude tự lập kế hoạch và dùng công cụ qua nhiều bước để đạt một mục tiêu
- Làm việc chỉ dùng được bằng tiếng Anh
> Tác nhân nhận mục tiêu, tự chia bước, hành động, xem kết quả và lặp lại cho tới khi xong.
? Sau khi Cowork và chat hợp nhất, bạn cần làm gì để giao một việc dài?
- Chuyển sang thẻ Cowork
* Chỉ cần mô tả việc trong cuộc trò chuyện, Claude tự quyết định cách làm
- Cài thêm một ứng dụng riêng
> Không còn phải chọn chế độ. Claude tự quyết định trả lời ngay hay làm việc dài hơi.
```

## Nguồn tham khảo

- [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)
- [Claude Cowork and chat are now one Claude](https://claude.com/blog/cowork-is-now-claude), blog của Claude, 16/09/2026
- [Get started with Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)
- [Bảng giá Claude](https://claude.com/pricing)
