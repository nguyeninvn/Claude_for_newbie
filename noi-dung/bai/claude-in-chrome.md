---
tieu-de: Claude in Chrome: để Claude duyệt web cùng bạn
tom-tat: Một tiện ích cho Chrome giúp Claude đọc, bấm và điền trên trang web. Tiện, nhưng là nơi cần cẩn thận nhất.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["chrome", "trình duyệt", "tiện ích", "extension", "duyệt web", "điền biểu mẫu", "browser", "cloud browser"]
---

> [!success]
> - Cài và mở được Claude in Chrome.
> - Biết ba “trình duyệt” Claude có thể dùng và khác nhau ở đâu.
> - Nắm các nguyên tắc an toàn riêng cho việc duyệt web.

## Claude in Chrome là gì

Là một tiện ích mở rộng cho Google Chrome. Sau khi cài, Claude có thể đọc trang bạn đang mở, bấm nút, gõ chữ và chuyển trang cùng bạn. Tính năng đã chính thức ra mắt từ 26/08/2026 và dành cho các gói trả phí.

Vài việc hợp để nhờ:

- Tóm tắt hoặc so sánh nội dung của các thẻ đang mở.
- Lấy thông tin từ một trang rồi điền vào biểu mẫu ở trang khác.
- Đi qua một quy trình nhiều bước trên một trang web mà bạn phải làm thường xuyên.

## Cài đặt

1. Mở **Google Chrome**. Các trình duyệt khác và điện thoại chưa được hỗ trợ.
2. Vào Chrome Web Store, tìm Claude và bấm **Add to Chrome**.
3. Đăng nhập bằng tài khoản Claude.
4. Ghim tiện ích: bấm biểu tượng mảnh ghép, rồi bấm hình ghim cạnh chữ Claude.
5. Cấp các quyền được yêu cầu, sau đó bấm biểu tượng Claude để mở bảng bên cạnh.

## Ba trình duyệt của Claude

| | Là gì | Đăng nhập của bạn |
|---|---|---|
| **Claude in Chrome** | Chrome thật của bạn | Có sẵn mọi phiên đăng nhập của bạn |
| **Trình duyệt tích hợp** | Một khung trình duyệt nằm trong Claude Desktop | Riêng biệt với Chrome của bạn |
| **Trình duyệt đám mây** | Chạy trên máy chủ của Anthropic | Không dùng máy của bạn |

Đọc và tra cứu thì tìm web thường là đủ. Trình duyệt chỉ cần cho những bước mà tìm web không làm được: đăng nhập, điền biểu mẫu, bấm qua nhiều màn hình.

## Phê duyệt và tiện ích đi kèm

- Bảng bên cạnh khởi đầu ở chế độ **Automatically approve**: Claude tự xét từng hành động về mặt an toàn và dừng lại hỏi khi cần bạn duyệt. Bạn đổi được chế độ này.
- Bật thông báo để biết khi Claude đang chờ bạn.
- Lời nhờ hay dùng có thể lưu thành **lối tắt**, gõ `/` để gọi lại.
- Có thể đặt lịch chạy lặp lại bằng biểu tượng đồng hồ trong bảng tiện ích. Việc nền chỉ chạy khi Chrome đang mở.

```prompt
tieu-de: So sánh sản phẩm từ các thẻ đang mở
khi-dung: Mở sẵn 3 đến 5 trang sản phẩm rồi mở bảng Claude in Chrome.
---
Mình đang mở [4] thẻ về [máy lọc không khí]. Hãy đọc cả [4] trang và lập bảng so sánh: tên, giá, diện tích phòng phù hợp, độ ồn, chi phí thay lõi lọc mỗi năm, thời hạn bảo hành.
Thông tin nào trang không ghi thì để “không ghi”, đừng suy đoán.
Cuối bảng, nêu lựa chọn hợp nhất cho [phòng ngủ 15 mét vuông, ngân sách 4 triệu] và lý do.
Chỉ đọc, không bấm mua, không thêm vào giỏ hàng.
```

## An toàn là trên hết

Chính Anthropic nói rõ: dùng Claude in Chrome có rủi ro, kể cả khi đã có các lớp bảo vệ. Lý do là trang web có thể chứa ==chỉ dẫn ẩn== nhằm lái Claude làm theo ý kẻ xấu, gọi là prompt injection.

> [!warning] Năm nguyên tắc khi cho Claude duyệt web
> 1. Không dùng với trang ngân hàng, y tế, dịch vụ công và các trang nhạy cảm khác.
> 2. Không nhập mật khẩu, thông tin thanh toán hay mã OTP vào trang mà Claude đang làm việc.
> 3. Để ý những thẻ đang mở: Claude có thể đọc được chúng.
> 4. Việc lạ hoặc khó hoàn tác thì chuyển sang duyệt tay.
> 5. Thấy Claude làm việc ngoài đề, mở trang lạ hay đòi quyền bất thường thì dừng ngay.

Bài [[an-toan-khi-giao-viec]] giải thích prompt injection bằng ví dụ.

> [!todo]
> Nếu bạn dùng gói trả phí: cài Claude in Chrome, mở ba trang về một món bạn định mua và thử prompt so sánh ở trên.

```trac-nghiem
? Vì sao việc cho Claude duyệt web rủi ro hơn việc trò chuyện thường?
- Vì trình duyệt chạy chậm hơn
* Vì trang web có thể chứa chỉ dẫn ẩn nhằm lái Claude làm điều bạn không muốn
- Vì Claude không đọc được trang web tiếng Việt
> Nội dung trên web không đáng tin như lời của bạn. Kẻ xấu có thể cài chỉ dẫn vào trang để đánh lừa.
? Việc nào KHÔNG nên giao cho Claude in Chrome?
- So sánh thông số ba mẫu điện thoại
- Tóm tắt một bài báo dài
* Đăng nhập ngân hàng và chuyển tiền
> Trang ngân hàng và các thao tác tài chính nằm trong nhóm nên tránh hoàn toàn.
```

## Nguồn tham khảo

- [Get started with Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome)
- [Use Claude in Chrome safely](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely)
- [Claude in Chrome is generally available](https://claude.com/blog/claude-in-chrome-generally-available), blog của Claude, 26/08/2026
- [Use the cloud browser in Claude](https://support.claude.com/en/articles/18442783-use-the-cloud-browser-in-claude)
- [Use the built-in browser in Claude Cowork](https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork)
