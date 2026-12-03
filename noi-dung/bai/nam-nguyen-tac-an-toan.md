---
tieu-de: Năm nguyên tắc an toàn từ ngày đầu
tom-tat: Năm thói quen nhỏ giúp bạn dùng Claude thoải mái mà không lộ thông tin, không tin nhầm và không gây chuyện ngoài ý muốn.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["an toàn", "bảo mật", "riêng tư", "mật khẩu", "kiểm chứng", "dữ liệu cá nhân", "trách nhiệm"]
---

> [!success]
> - Biết những thứ không bao giờ nên dán vào Claude.
> - Có thói quen kiểm chứng với thông tin quan trọng.
> - Biết hai công tắc riêng tư nên xem ngay hôm nay.

## 1. Không đưa bí mật vào cuộc trò chuyện

Đừng dán mật khẩu, mã OTP, số thẻ ngân hàng, ảnh giấy tờ tùy thân, hay dữ liệu mật của công ty khi chưa được phép. Cần Claude giúp với một tài liệu nhạy cảm thì hãy ==che hoặc thay thông tin định danh== trước, ví dụ đổi tên thật thành “Khách hàng A”.

## 2. Việc quan trọng thì phải kiểm chứng

Claude có thể sai mà giọng vẫn tự tin. Với sức khỏe, pháp lý, tiền bạc và mọi con số bạn sẽ đem đi dùng, hãy coi câu trả lời là ==bản nháp để kiểm tra==, chưa phải kết luận.

```luong
tieu-de: Ba bước kiểm chứng nhanh
Hỏi nguồn | Bảo Claude tìm web và dẫn liên kết
Mở nguồn ra đọc | Xem nguồn có nói đúng như vậy không
Tự quyết định | Việc hệ trọng thì hỏi thêm người có chuyên môn
```

## 3. Biết dữ liệu của mình đi đâu

Với gói cá nhân, bạn tự quyết định có cho Anthropic dùng các cuộc trò chuyện để cải thiện mô hình hay không.

1. Vào **Settings**, chọn **Privacy**.
2. Tìm mục về việc giúp cải thiện mô hình (tên mục có thể là “Help improve Claude” hoặc tương tự) rồi bật hoặc tắt theo ý bạn.

Cần hỏi một chuyện riêng tư? Dùng **chat ẩn danh** bằng biểu tượng con ma ở góc trên bên phải: cuộc trò chuyện đó không lưu vào lịch sử và không lưu vào trí nhớ. Bài [[quyen-rieng-tu]] nói kỹ hơn.

## 4. Bạn chịu trách nhiệm về sản phẩm cuối

Email gửi sếp, bài nộp cho thầy cô, báo cáo gửi khách: đứng tên là bạn. Hãy đọc lại, sửa cho đúng giọng của mình và kiểm tra số liệu trước khi gửi. Trong học tập, hãy theo quy định của trường về việc dùng AI, xem bài [[viet-luan-liem-chinh]].

## 5. Cẩn thận khi cho Claude quyền hành động

Claude ngày nay không chỉ trả lời. Nó có thể đọc hộp thư, sửa tệp, bấm trên trang web nếu bạn cho phép. Quyền càng lớn thì càng phải cẩn thận:

- Chỉ kết nối những ứng dụng bạn thật sự cần, và ngắt khi không dùng nữa.
- Việc lạ hoặc khó hoàn tác thì chọn chế độ để Claude **hỏi trước khi làm**.
- Không để Claude tự gửi tin nhắn, tự mua hàng, tự xóa dữ liệu khi bạn chưa xem lại.

Phần này được nói kỹ ở bài [[an-toan-khi-giao-viec]], bạn sẽ học sau khi đã quen với các tính năng cơ bản.

> [!important]
> Tóm lại trong một câu: **coi Claude như một cộng sự giỏi nhưng mới vào làm**. Bạn giao việc, bạn kiểm tra, bạn quyết định, và có những thứ bạn không đưa cho người mới.

> [!todo]
> Mở Settings, vào Privacy, đọc qua các lựa chọn và quyết định có cho dùng dữ liệu của bạn để cải thiện mô hình hay không. Sau đó thử mở một cuộc chat ẩn danh.

```trac-nghiem
? Bạn muốn nhờ Claude soát một hợp đồng có tên và số tài khoản của khách. Nên làm gì trước?
* Che hoặc thay các thông tin định danh, và chắc rằng mình được phép dùng tài liệu đó
- Cứ dán nguyên văn, Claude tự biết bỏ qua thông tin nhạy cảm
- Chụp ảnh hợp đồng thay vì dán chữ để an toàn hơn
> Thông tin đã đưa vào thì đã rời khỏi tay bạn. Che thông tin định danh trước, và tôn trọng quy định của công ty.
? Claude trả lời một câu hỏi về liều thuốc. Cách dùng đúng là gì?
- Tin ngay vì câu trả lời rất chi tiết
* Coi là thông tin tham khảo và đối chiếu với nhãn thuốc, dược sĩ hoặc bác sĩ
- Hỏi lại Claude ba lần, nếu giống nhau thì đúng
> Với sức khỏe, pháp lý và tiền bạc, câu trả lời của Claude chỉ là điểm bắt đầu. Hỏi lại nhiều lần không thay cho việc kiểm chứng với nguồn đáng tin.
```

## Nguồn tham khảo

- [How do I change my model improvement privacy settings?](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings), trung tâm quyền riêng tư của Anthropic
- [Use incognito chats](https://support.claude.com/en/articles/12260368-use-incognito-chats)
- [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)
- [Use connectors to extend Claude's capabilities](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)
