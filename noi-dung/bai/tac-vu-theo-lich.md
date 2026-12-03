---
tieu-de: Tác vụ theo lịch: để Claude tự chạy mỗi ngày
tom-tat: Việc lặp lại thì dặn một lần. Claude chạy đúng giờ, kể cả khi máy bạn đang tắt, và để sẵn kết quả chờ bạn.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["lịch", "scheduled task", "tác vụ theo lịch", "tự động", "hằng ngày", "hằng tuần", "bản tin sáng", "định kỳ"]
---

> [!success]
> - Tạo được một tác vụ chạy theo lịch.
> - Hiểu việc nào chạy trên đám mây, việc nào cần máy bạn đang mở.
> - Biết viết lời dặn cho một việc không có ai ngồi canh.

## Tác vụ theo lịch là gì

Là một việc bạn dặn một lần để Claude tự chạy theo chu kỳ: mỗi giờ, mỗi ngày, các ngày trong tuần, mỗi tuần, hoặc khi bạn bấm chạy. Tính năng có ở các gói trả phí.

```dong-thoi-gian
tieu-de: Một ngày có ba tác vụ theo lịch
7:00 | Bản tin sáng | Lịch hôm nay, thư cần trả lời, ba việc ưu tiên
12:00 | Điểm tin ngành | Năm tin đáng đọc kèm đường dẫn
Thứ Sáu 16:00 | Báo cáo tuần | Tổng hợp việc đã xong từ các ghi chú trong tuần
```

## Tạo một tác vụ

1. Trong bất kỳ cuộc trò chuyện nào, mô tả việc cần làm và tần suất. Ví dụ: *“Mỗi sáng thứ Hai tới thứ Sáu lúc 7 giờ, hãy tóm tắt lịch và thư chưa đọc của mình.”*
2. Trả lời các câu hỏi Claude đặt ra.
3. Xem lại tên, lịch chạy và lời dặn mà Claude đề xuất, rồi bấm **Schedule**.

Ở giao diện cũ hơn, bạn vào mục **Scheduled** ở thanh bên và bấm **New task**.

## Chạy ở đâu

| Loại việc | Chạy ở đâu | Điều kiện |
|---|---|---|
| Tìm web, dùng ứng dụng đã kết nối, tạo tệp | Trên đám mây | Không cần máy bạn bật |
| Việc dùng thư mục trên máy | Trên máy bạn | Máy phải thức và Claude Desktop đang mở |

Khi bạn gắn một thư mục vào tác vụ, lựa chọn **Require this computer** được bật: việc chỉ chạy khi máy bạn sẵn sàng.

## Viết lời dặn cho việc không ai canh

Mỗi lần chạy là một phiên mới, ==không nhớ gì từ lần chạy trước==. Lời dặn vì thế phải tự đứng được một mình.

```prompt
tieu-de: Bản tin sáng mỗi ngày
khi-dung: Cần kết nối Lịch và hộp thư trước. Dán làm lời dặn của tác vụ theo lịch.
---
Mỗi lần chạy, hãy làm bản tin sáng cho mình:

1. Lịch hôm nay: liệt kê các cuộc họp theo giờ, cuộc nào cần chuẩn bị thì ghi chú.
2. Thư đến từ hôm qua: chọn tối đa 5 thư cần mình trả lời, mỗi thư tóm tắt trong một dòng.
3. Ba việc nên ưu tiên hôm nay, suy ra từ hai phần trên.

Viết ngắn gọn, đọc xong trong một phút. Chỉ đọc, không gửi thư, không sửa lịch.
Nếu không truy cập được lịch hoặc hộp thư, hãy nói rõ phần nào bị thiếu thay vì bỏ qua.
```

```prompt
tieu-de: Theo dõi một chủ đề hằng tuần
---
Mỗi lần chạy, hãy tìm trên web những thay đổi mới trong 7 ngày qua về [chủ đề].
Chỉ dùng nguồn [trang chính thức, báo lớn]. Mỗi tin một dòng tóm tắt kèm đường dẫn và ngày đăng.
Nếu tuần này không có gì đáng kể, hãy nói thẳng “không có gì mới”, đừng cố tìm cho đủ.
Cuối cùng, nêu một tin đáng để mình đọc kỹ nhất và lý do.
```

## Quản lý tác vụ

Trong trang **Scheduled**, bạn xem được các lần chạy sắp tới và đã qua, sửa lời dặn, đổi lịch, tạm dừng, chạy ngay hoặc xóa.

> [!warning] Ba điều cần nhớ với việc chạy tự động
> - Nếu một công cụ được đặt “Always ask”, tác vụ có thể dừng chờ bạn hoặc kết thúc mà không dùng công cụ đó.
> - Đừng để tác vụ không người canh tự gửi tin, tự mua hàng hay đụng vào dữ liệu riêng tư.
> - Thỉnh thoảng đọc lại kết quả. Tạm dừng những tác vụ bạn không còn cần, vì mỗi lần chạy đều tính vào hạn mức.

> [!info] Ví dụ ngay trước mắt bạn
> Kho tư liệu này được thiết kế để cập nhật bằng chính một tác vụ theo lịch: mỗi ngày Claude đối chiếu các nguồn chính thức, viết bản tin mới và sửa những bài bị ảnh hưởng. Xem trang [[gioi-thieu]] để biết quy trình.

> [!todo]
> Tạo một tác vụ theo lịch đơn giản, chỉ đọc: mỗi sáng thứ Hai tìm 3 tin mới về lĩnh vực của bạn. Sau hai tuần, quyết định giữ hay tắt.

```trac-nghiem
? Tác vụ theo lịch dùng thư mục trên máy tính của bạn sẽ chạy khi nào?
- Bất cứ lúc nào, kể cả khi máy tắt
* Chỉ khi máy đang thức và Claude Desktop đang mở
- Chỉ vào ban đêm
> Việc dùng tệp trong máy cần máy sẵn sàng. Việc trên đám mây thì không.
? Vì sao lời dặn của tác vụ theo lịch phải viết thật đầy đủ?
* Vì mỗi lần chạy là một phiên mới, không nhớ lần trước
- Vì Claude chỉ đọc lời dặn một lần duy nhất trong đời
- Vì lời dặn ngắn sẽ bị từ chối
> Không có ai ngồi cạnh để giải thích thêm, và phiên mới không mang theo ngữ cảnh cũ.
```

## Nguồn tham khảo

- [Schedule recurring tasks in Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)
- [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)
- [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)
