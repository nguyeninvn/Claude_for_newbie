---
tieu-de: Giao một việc trọn gói
tom-tat: Ba điều phải nói khi giao việc, hai chế độ phê duyệt, và cách theo dõi một việc đang chạy.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["giao việc", "task", "auto", "manual", "phê duyệt", "kết quả", "đầu vào", "theo dõi", "recents"]
---

> [!success]
> - Viết được lời giao việc đủ ba phần: kết quả, định dạng, đầu vào.
> - Chọn đúng chế độ phê duyệt cho từng loại việc.
> - Biết theo dõi, dừng và đổi hướng một việc đang chạy.

## Ba điều phải nói

Trang trợ giúp của Claude khuyên mỗi lời giao việc nên nêu ba thứ:

```luong
tieu-de: Lời giao việc đủ ý
Kết quả | Bạn muốn cầm gì trong tay khi xong. Ví dụ: một bản tóm tắt một trang
Định dạng | Tệp Word, bộ slide, bảng tính, hay tin nhắn để dán vào Slack
Đầu vào | Tệp, đường dẫn, ứng dụng mà Claude nên dùng
```

```prompt
tieu-de: Mẫu giao việc trọn gói
khi-dung: Dùng cho việc nhiều bước mà bạn muốn Claude tự làm từ đầu tới cuối.
---
Việc cần làm: [mô tả kết quả cuối cùng trong một câu].

Đầu vào: [tệp đính kèm / thư mục / ứng dụng đã kết nối / tìm trên web].
Kết quả giao lại: [một tệp Excel / một doc / một bộ slide], gồm [các phần cần có].
Thế nào là đạt: [tiêu chí kiểm tra, ví dụ “tổng các dòng phải khớp với tổng trên hóa đơn”].

Giới hạn: không [gửi thư / xóa tệp / mua hàng] khi chưa hỏi mình.
Nếu thiếu thông tin quan trọng thì hỏi mình trước khi bắt đầu. Những chỗ phải đoán thì ghi rõ trong phần tóm tắt cuối.
```

## Hai chế độ phê duyệt

Ở ô nhập có một thiết lập quyết định Claude tự chủ tới đâu. Thiết lập này áp dụng cho cả cuộc trò chuyện.

| Chế độ | Claude làm gì | Dùng khi |
|---|---|---|
| **Auto** | Làm liền mạch, không hỏi từng bước. Các kiểm tra an toàn tự động chạy trước phần lớn hành động | Việc quen, dễ hoàn tác, trong phạm vi bạn đã khoanh |
| **Manual** | Hỏi và chờ bạn duyệt trước mỗi hành động | Việc lạ, nhạy cảm, hoặc khó hoàn tác |

Bạn đổi chế độ bất cứ lúc nào, và có thể dừng hoặc đổi hướng Claude ngay giữa chừng. Với từng công cụ của connector, bạn còn có thể đặt riêng **Always ask**.

```cay
{"tieu-de": "Việc này nên để Auto hay Manual?", "bat-dau": "q1", "nut": {
"q1": {"hoi": "Việc có đụng tới thứ khó lấy lại không (gửi thư, xóa tệp, thanh toán, đăng bài)?", "chon": [["Có", "manual"], ["Không", "q2"]]},
"q2": {"hoi": "Bạn đã từng giao việc tương tự và kết quả ổn chưa?", "chon": [["Rồi", "auto"], ["Chưa, lần đầu", "q3"]]},
"q3": {"hoi": "Việc chỉ đọc và tạo tệp mới, không sửa hay xóa thứ có sẵn?", "chon": [["Đúng", "auto2"], ["Không, có sửa tệp có sẵn", "manual2"]]},
"manual": {"ket": "Chọn **Manual**. Với hành động khó hoàn tác, một bước duyệt của bạn rẻ hơn nhiều so với việc sửa hậu quả."},
"manual2": {"ket": "Lần đầu nên chọn **Manual** và làm trên bản sao của tệp. Quen rồi hãy chuyển sang Auto."},
"auto": {"ket": "**Auto** là hợp lý. Vẫn nên đọc phần tóm tắt cuối và mở sản phẩm ra kiểm tra."},
"auto2": {"ket": "Có thể dùng **Auto**. Việc chỉ đọc và tạo mới thì ít rủi ro. Kiểm tra kỹ kết quả lần đầu."}
}}
```

## Theo dõi một việc đang chạy

```hoi-thoai
tieu-de: Một việc được giao trông như thế nào
ban: [Đính kèm: thư mục “Hóa đơn quý 3”, 42 tệp PDF]
Lập một tệp Excel tổng hợp chi phí quý 3 từ các hóa đơn này: ngày, nhà cung cấp, hạng mục, số tiền trước thuế, thuế, tổng. Thêm một sheet tổng theo hạng mục. Hóa đơn nào đọc không chắc thì đánh dấu để mình xem lại.
claude: [Đang đọc 42 tệp PDF]
[Đang trích số liệu và đối chiếu tổng]
[Đã tạo tệp: chi-phi-quy-3.xlsx]
Xong rồi. Tệp có 2 sheet: “Chi tiết” gồm 42 dòng và “Theo hạng mục”.

Có 3 hóa đơn mình đánh dấu vàng vì bản chụp mờ ở phần thuế. Tổng chi phí quý 3 là 186.420.000 đồng, khớp với tổng cộng của từng hóa đơn đọc được.
```

- Các việc đang chạy và đã xong nằm trong **Recents** cùng với các cuộc trò chuyện.
- Việc chạy trên đám mây tiếp tục khi bạn rời trang. Việc dùng tệp hoặc ứng dụng trên máy thì cần Claude Desktop đang mở.
- Từ điện thoại, bạn xem tiến độ, trả lời câu hỏi của Claude và đổi hướng được.
- Nhiều việc có thể chạy cùng lúc.

> [!tip] Giao việc lần đầu: bắt đầu nhỏ
> Chọn một việc chỉ đọc và tạo tệp mới, có đáp án bạn tự kiểm tra được. Sau vài lần thấy ổn, hãy tăng dần độ khó và quyền hạn.

> [!todo]
> Lấy một trong ba việc bạn đã ghi ở bài trước. Viết lời giao việc theo mẫu, chọn chế độ phê duyệt phù hợp và giao thử.

```trac-nghiem
? Ba thứ nên có trong mọi lời giao việc là gì?
- Lời chào, lời cảm ơn, chữ ký
* Kết quả mong muốn, định dạng và đầu vào
- Tên mô hình, mức effort, ngôn ngữ
> Kết quả, định dạng, đầu vào là ba thứ trang trợ giúp của Claude khuyên nêu rõ.
? Bạn giao Claude dọn hộp thư và trả lời khách thay bạn lần đầu tiên. Nên chọn chế độ nào?
- Auto, cho nhanh
* Manual, để duyệt từng thư trước khi gửi
- Chế độ nào cũng như nhau
> Gửi thư là hành động khó hoàn tác. Lần đầu luôn nên duyệt tay.
```

## Nguồn tham khảo

- [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude) (ba phần của lời giao việc, chế độ Auto và Manual)
- [Manage Claude's tool access](https://support.claude.com/en/articles/13730515-manage-claude-s-tool-access)
- [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)
