---
tieu-de: Cuộc trò chuyện đầu tiên
tom-tat: Làm quen màn hình, gửi lời nhờ đầu tiên, hỏi tiếp và sửa cho tới khi ưng. Học xong bài này là bạn dùng được Claude.
thoi-luong: 10
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["bắt đầu", "đăng ký", "đăng nhập", "giao diện", "màn hình", "hỏi tiếp", "cuộc trò chuyện", "recents"]
---

> [!success]
> - Nhận ra năm khu vực chính trên màn hình.
> - Gửi được một lời nhờ rõ ràng và biết cách hỏi tiếp.
> - Biết sắp xếp các cuộc trò chuyện cho gọn.

## Đăng ký và đăng nhập

1. Mở **claude.ai** trên trình duyệt, hoặc mở ứng dụng Claude.
2. Tạo tài khoản theo hướng dẫn trên màn hình. Claude có thể yêu cầu xác minh số điện thoại.
3. Đăng nhập. Bạn sẽ thấy ô nhập với lời chào.

## Làm quen màn hình

```hinh
ten: giao-dien-chat
chu-thich: Sơ đồ phác, không phải ảnh chụp. Vị trí và tên nút có thể đổi theo phiên bản ứng dụng.
```

## Vòng lặp cơ bản

```luong
tieu-de: Mọi cuộc trò chuyện tốt đều đi theo vòng này
vong: Lặp lại bước 3 và 4 tới khi ưng ý
Nói rõ bạn cần gì | Việc gì, cho ai, dài bao nhiêu
Đọc câu trả lời | Chỗ nào ổn, chỗ nào chưa
Góp ý cụ thể | Ngắn hơn, đổi giọng, thêm ví dụ
Nhận bản sửa | Chép, tải về hoặc hỏi tiếp
```

Đừng xóa đi viết lại từ đầu khi chưa ưng. Claude nhớ toàn bộ những gì đã nói trong cuộc trò chuyện, nên bạn chỉ cần ==nói điều muốn đổi==.

```hoi-thoai
tieu-de: Hỏi tiếp thay vì hỏi lại
ban: Viết giúp mình lời chúc mừng sinh nhật chị trưởng phòng, mình là nhân viên mới vào được 2 tháng.
claude: Chúc mừng sinh nhật chị Lan! Hai tháng qua em học được rất nhiều từ cách chị dẫn dắt cả phòng. Chúc chị tuổi mới thật nhiều sức khỏe, niềm vui và những dự án thành công.
ban: Ổn rồi, nhưng ngắn lại còn 2 câu và bớt trang trọng một chút, phòng mình khá thoải mái.
claude: Chúc mừng sinh nhật chị Lan! Chúc chị tuổi mới vui khỏe, và cảm ơn chị vì hai tháng qua đã kiên nhẫn với “lính mới” là em.
```

## Những thao tác nên biết ngay

- **Dừng giữa chừng**: bấm nút dừng khi thấy Claude đi sai hướng, rồi nói lại cho rõ.
- **Mở cuộc trò chuyện mới** khi đổi chủ đề. Mỗi chủ đề một cuộc trò chuyện giúp Claude tập trung và bạn dễ tìm lại.
- **Đổi tên, xóa cuộc trò chuyện** trong danh sách Recents ở thanh bên.
- **Đính kèm tệp hoặc ảnh** bằng nút dấu cộng, kéo thả, hoặc dán ảnh từ bộ nhớ tạm. Xem bài [[tai-tep-va-hinh-anh]].

> [!tip] Bốn mẹo từ chính trang trợ giúp của Claude
> Bắt đầu bằng câu hỏi đơn giản. Nói cụ thể điều mình cần. Tinh chỉnh và hỏi tiếp. Thử nhiều loại việc khác nhau, từ câu hỏi nhỏ đến dự án lớn.

> [!todo]
> Nhờ Claude viết một tin nhắn bạn thật sự cần gửi hôm nay. Sau đó góp ý ít nhất hai lượt (ví dụ đổi độ dài và đổi giọng văn) trước khi dùng.

```trac-nghiem
? Claude viết một email quá dài. Cách làm nào hiệu quả nhất?
- Mở cuộc trò chuyện mới và gõ lại toàn bộ yêu cầu
* Trả lời ngay bên dưới: “Rút còn 5 câu, giữ ý về hạn nộp”
- Bấm thử lại nhiều lần cho tới khi ra bản ngắn
> Claude nhớ ngữ cảnh trong cuộc trò chuyện. Góp ý cụ thể là cách nhanh nhất để có bản đúng ý.
? Khi nào nên mở cuộc trò chuyện mới?
* Khi chuyển sang một chủ đề khác
- Sau mỗi câu hỏi
- Không bao giờ, dồn mọi thứ vào một cuộc cho tiện
> Mỗi chủ đề một cuộc trò chuyện giúp Claude tập trung, tiết kiệm hạn mức và dễ tìm lại về sau.
```

## Nguồn tham khảo

- [Get started with Claude](https://support.claude.com/en/articles/8114491-get-started-with-claude)
- [Verify your phone number](https://support.claude.com/en/articles/8287232-verify-your-phone-number)
- [Delete or rename a conversation](https://support.claude.com/en/articles/8230524-delete-or-rename-a-conversation)
- [Upload files to Claude](https://support.claude.com/en/articles/8241126-upload-files-to-claude)
