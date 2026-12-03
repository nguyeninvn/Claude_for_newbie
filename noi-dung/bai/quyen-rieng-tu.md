---
tieu-de: Quyền riêng tư và dữ liệu của bạn
tom-tat: Những gì bạn gõ vào đi đâu, được dùng làm gì, và các công tắc bạn nên biết để tự quyết định.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["riêng tư", "dữ liệu", "huấn luyện mô hình", "privacy", "ẩn danh", "xóa", "bảo mật", "team", "enterprise"]
---

> [!success]
> - Biết công tắc quyết định dữ liệu của bạn có được dùng để cải thiện mô hình hay không.
> - Nắm bốn lớp kiểm soát riêng tư.
> - Biết khác biệt giữa gói cá nhân và gói tổ chức.

## Công tắc quan trọng nhất

Với các gói cá nhân, bạn tự quyết định có cho Anthropic dùng các cuộc trò chuyện và phiên lập trình của mình để cải thiện mô hình hay không.

1. Mở menu ở tên của bạn, chọn **Settings**.
2. Chọn **Privacy**.
3. Tìm mục về việc giúp cải thiện mô hình (tên mục có thể là “Help improve Claude” hoặc tương tự) và bật hoặc tắt.

Khi bạn tắt:

- Các cuộc trò chuyện mới sẽ không được dùng cho việc huấn luyện về sau.
- Dữ liệu đã nằm trong đợt huấn luyện đã bắt đầu, hoặc trong mô hình đã huấn luyện xong, thì không rút lại được.
- Các cuộc trò chuyện bị hệ thống an toàn gắn cờ vẫn có thể được dùng cho việc bảo đảm an toàn và thực thi chính sách.

## Bốn lớp kiểm soát

```bac
tieu-de: Từ thiết lập chung tới từng cuộc trò chuyện
Công tắc huấn luyện | Settings, mục Privacy. Áp dụng cho cả tài khoản | Cả tài khoản
Trí nhớ | Xem, sửa, xóa, tạm dừng những gì Claude nhớ | Nhiều cuộc
Tắt trí nhớ cho một cuộc | Tắt Memory trước tin nhắn đầu tiên | Một cuộc
Chat ẩn danh | Không lưu lịch sử, không ghi nhớ | Không để lại gì
```

Chi tiết về trí nhớ và chat ẩn danh nằm ở bài [[tri-nho]].

## Gói cá nhân và gói tổ chức khác nhau

| | Free, Pro, Max, Ultra | Team, Enterprise |
|---|---|---|
| Dùng nội dung để huấn luyện mô hình | Bạn tự chọn bật hoặc tắt | Mặc định là không |
| Ai quản lý thiết lập | Bạn | Quản trị viên của tổ chức |

Nếu bạn dùng Claude do công ty cấp, quản trị viên có thể quyết định nhiều thứ thay bạn, kể cả việc bật tắt tính năng. Hãy đọc quy định nội bộ.

## Dữ liệu còn đi đâu nữa

- **Ứng dụng đã kết nối**: khi dùng connector, dịch vụ bên thứ ba xử lý dữ liệu theo điều khoản của họ.
- **Artifact đã chia sẻ**: ai có quyền thì xem được nội dung và dữ liệu lưu trong đó.
- **Cuộc trò chuyện đã chia sẻ**: bạn chia sẻ được cho người cụ thể hoặc bằng đường dẫn công khai, và bỏ chia sẻ được.
- **Giọng nói**: có một thiết lập riêng về việc chia sẻ bản ghi giọng nói với Anthropic.

## Thói quen tốt

```luong
tieu-de: Trước khi dán một thứ nhạy cảm
Có cần thiết không | Claude có làm được việc mà không cần chi tiết này không
Che định danh | Đổi tên thật, số điện thoại, số tài khoản thành nhãn
Chọn đúng chế độ | Việc riêng tư thì dùng chat ẩn danh
Dọn dẹp định kỳ | Xóa cuộc trò chuyện và mục trí nhớ không còn cần
```

> [!warning]
> Dữ liệu của người khác (khách hàng, bệnh nhân, học sinh, đồng nghiệp) không phải của bạn để tùy ý chia sẻ. Hãy tuân theo pháp luật và quy định nơi bạn làm việc.

> [!todo]
> Mở Settings, vào Privacy. Đọc từng mục và đưa ra lựa chọn có chủ ý cho từng công tắc.

```trac-nghiem
? Bạn dùng gói Pro và tắt công tắc cho phép dùng dữ liệu để cải thiện mô hình. Điều gì xảy ra?
* Các cuộc trò chuyện mới sẽ không được dùng cho việc huấn luyện về sau
- Mọi dữ liệu cũ bị xóa ngay khỏi các mô hình đã huấn luyện
- Tài khoản bị hạ xuống gói Free
> Thiết lập áp dụng cho tương lai. Những gì đã nằm trong mô hình đã huấn luyện thì không rút lại được.
? Với gói Team và Enterprise, nội dung của tổ chức có được dùng để huấn luyện mô hình không?
- Luôn luôn có
* Mặc định là không
- Tùy từng nhân viên tự chọn
> Bảng giá chính thức ghi “None by default” cho Team và Enterprise.
```

## Nguồn tham khảo

- [How do I change my model improvement privacy settings?](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings), trung tâm quyền riêng tư của Anthropic
- [Bảng giá Claude](https://claude.com/pricing) (dòng Model training)
- [Use incognito chats](https://support.claude.com/en/articles/12260368-use-incognito-chats)
- [Share and unshare chats](https://support.claude.com/en/articles/10593882-share-and-unshare-chats)
- [Share your voice recordings with Anthropic](https://support.claude.com/en/articles/17644704-share-your-voice-recordings-with-anthropic)
