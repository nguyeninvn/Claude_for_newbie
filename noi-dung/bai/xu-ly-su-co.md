---
tieu-de: Xử lý sự cố và câu hỏi thường gặp
tom-tat: Mười hai tình huống người mới hay gặp, mỗi tình huống một cách xử lý ngắn gọn.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["sự cố", "lỗi", "hỏi đáp", "FAQ", "không thấy tính năng", "từ chối", "chậm", "hỗ trợ", "status"]
---

> [!success]
> - Tự gỡ được các vướng mắc phổ biến.
> - Biết xem tình trạng hệ thống và liên hệ hỗ trợ ở đâu.

## Về câu trả lời

**Claude quên điều đã nói ở đầu cuộc trò chuyện.**
Cuộc trò chuyện đã quá dài. Mở cuộc mới, dán bản tóm tắt. Việc dài hơi thì dùng [[projects]].

**Claude trả lời sai hoặc bịa nguồn.**
Yêu cầu tìm web, dẫn nguồn, rồi mở nguồn ra đọc. Xem [[khi-claude-sai]].

**Câu trả lời chung chung, nhạt.**
Lời nhờ đang thiếu bối cảnh. Thêm người đọc, mục đích và ví dụ. Xem [[cong-thuc-prompt]].

**Claude từ chối giúp.**
Đọc kỹ lý do Claude nêu. Nếu yêu cầu của bạn chính đáng nhưng bị hiểu nhầm, hãy giải thích rõ mục đích và bối cảnh. Có những việc Claude sẽ không làm dù bạn nói thế nào, vì lý do an toàn.

**Claude trả lời bằng tiếng Anh.**
Nói thẳng: *“Trả lời bằng tiếng Việt.”* Muốn lâu dài thì ghi vào Instructions, xem [[ca-nhan-hoa]].

## Về tính năng

**Tôi không thấy tính năng mà bài học nhắc tới.**
Có bốn lý do thường gặp:

```trung-tam
tieu-de: Vì sao một tính năng chưa hiện ra với bạn
tam: Không thấy tính năng
Gói | Tính năng chỉ có ở gói cao hơn
Đang mở dần | Anthropic bật cho từng nhóm tài khoản theo đợt
Beta hoặc theo vùng | Chưa mở ở nước bạn hoặc phải tự bật
Quản trị viên | Tài khoản công ty bị tắt tính năng đó
```

**Tôi không thấy thẻ Cowork nữa.**
Từ tháng 9/2026, Cowork và chat đã gộp làm một. Mọi khả năng cũ nằm ngay trong cuộc trò chuyện. Xem [[tu-tro-ly-den-tac-nhan]].

**Mô hình tôi hay dùng biến mất khỏi danh sách.**
Mô hình cũ được gỡ dần. Chuyển sang mô hình mới cùng dòng. Xem [[cac-mo-hinh-claude]].

**Claude không đọc được tệp của tôi.**
Kiểm tra loại tệp, dung lượng và số trang. Tệp Excel cần bật tính năng tạo tệp và chạy mã. Xem [[tai-tep-va-hinh-anh]].

## Về tài khoản và hệ thống

**Tôi hết lượt quá nhanh.**
Xem Settings, mục Usage, rồi áp dụng các thói quen ở bài [[gioi-han-su-dung]].

**Claude chạy chậm hoặc báo lỗi.**
Xem trang tình trạng hệ thống chính thức để biết có sự cố chung hay không. Nếu hệ thống bình thường, thử tải lại trang, mở cuộc trò chuyện mới, hoặc cập nhật ứng dụng.

**Tôi cần hỗ trợ về thanh toán hoặc tài khoản.**
Vào trung tâm trợ giúp của Claude. Ở đó có bài hướng dẫn cách liên hệ đội hỗ trợ, cùng các bài về hóa đơn và hủy gói.

```luong
tieu-de: Quy trình gỡ rối chung
Đọc kỹ thông báo | Phần lớn thông báo lỗi đã nói rõ nguyên nhân
Thử cách đơn giản | Tải lại, cuộc trò chuyện mới, cập nhật ứng dụng
Xem tình trạng hệ thống | Có sự cố chung thì chỉ cần chờ
Tìm trong trung tâm trợ giúp | Gõ từ khóa tiếng Anh của tính năng
Liên hệ hỗ trợ | Kèm mô tả, ảnh chụp và thời điểm xảy ra
```

> [!tip] Nhờ chính Claude gỡ rối
> Dán thông báo lỗi vào và hỏi: *“Thông báo này nghĩa là gì và mình nên thử những gì, theo thứ tự từ dễ tới khó?”* Với câu hỏi về chính sản phẩm Claude, hãy yêu cầu nó tìm trên trang trợ giúp chính thức và dẫn đường dẫn, vì thông tin về sản phẩm thay đổi nhanh.

```trac-nghiem
? Bạn không thấy một tính năng mà người khác đang dùng. Lý do nào KHÔNG hợp lý?
- Tính năng đang được mở dần theo đợt
- Tính năng chỉ có ở gói cao hơn
* Claude cố tình giấu tính năng với bạn
> Bốn lý do thường gặp là gói, đang mở dần, beta hoặc theo vùng, và thiết lập của quản trị viên.
? Claude báo lỗi liên tục. Nên kiểm tra gì trước tiên?
* Trang tình trạng hệ thống chính thức, rồi thử tải lại
- Gỡ và cài lại hệ điều hành
- Tạo tài khoản mới
> Nếu có sự cố chung thì chỉ cần chờ. Trang tình trạng hệ thống cho biết điều đó trong vài giây.
```

## Nguồn tham khảo

- [Claude Status](https://status.claude.com/), trang tình trạng hệ thống chính thức
- [How to get support](https://support.claude.com/en/articles/9015913-how-to-get-support)
- [Trung tâm trợ giúp của Claude](https://support.claude.com)
- [Available beta and research preview features](https://support.claude.com/en/articles/14503520-available-beta-and-research-preview-features)
