---
tieu-de: Artifacts: biến câu trả lời thành sản phẩm
tom-tat: Tài liệu, slide, bản thiết kế, bảng tính, trang web nhỏ. Tạo ngay trong cuộc trò chuyện, sửa tiếp, chia sẻ và xuất ra tệp.
thoi-luong: 10
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["artifact", "docs", "slides", "design", "sheets", "whiteboards", "data", "motion", "xuất tệp", "chia sẻ", "tài liệu", "trình chiếu"]
---

> [!success]
> - Hiểu artifact khác câu trả lời thường ở chỗ nào.
> - Biết các loại artifact và loại nào có ở gói của mình.
> - Tạo, sửa, chia sẻ và xuất được một artifact.

## Artifact là gì

**Artifact** là sản phẩm Claude tạo ra mà bạn có thể sửa, mở lại và chia sẻ. Nó mở ra ==bên cạnh cuộc trò chuyện== chứ không trôi theo dòng tin nhắn. Claude tạo artifact khi nội dung đủ lớn, đứng độc lập được và có khả năng được dùng lại.

```hinh
ten: giao-dien-artifact
chu-thich: Sơ đồ phác. Bên trái bạn nói, bên phải sản phẩm thay đổi theo.
```

## Các loại artifact

```bang-du-kien
ten: loai-artifact
```

## Tạo một artifact

1. Kiểm tra mục **Create and edit files** đang bật trong **Settings**, phần **Capabilities**.
2. Trong bất kỳ cuộc trò chuyện nào, nhờ Claude tạo sản phẩm. Hoặc bấm **Output** ở ô nhập rồi chọn một mẫu.
3. Bạn cũng có thể vào mục **Artifacts** và chọn mẫu từ đó.

```prompt
tieu-de: Tạo một tài liệu bằng Claude Docs
---
Tạo giúp mình một doc: [loại tài liệu, ví dụ “kế hoạch ra mắt sản phẩm”].
Mục đích: [để làm gì]. Người đọc: [ai].
Nội dung chính cần có: [liệt kê các ý].
Trước khi viết, hãy hỏi mình những gì còn thiếu.
```

```prompt
tieu-de: Biến ghi chú thành bộ slide
---
Dựa trên [ghi chú mình dán bên dưới hoặc tệp đính kèm], hãy làm một bộ slide [8] trang để trình bày với [ai] trong [10 phút].
Mỗi slide một ý chính, tiêu đề là một câu khẳng định. Slide cuối là việc cần quyết định.
```

## Sửa, chia sẻ, xuất ra

```trung-tam
tieu-de: Sau khi có artifact, bạn làm được gì
tam: Artifact
Nhờ Claude sửa | Nói điều muốn đổi trong cuộc trò chuyện
Sửa trực tiếp | Gõ thẳng vào tài liệu, kéo thả trên bản thiết kế
Bình luận | Gắn thẻ Claude trong bình luận để nhờ sửa một đoạn
Chia sẻ | Bấm Share, chọn ai được xem, bình luận hay sửa
Xuất tệp | Bấm Export để tải về
Mở lại | Tất cả nằm ở mục Artifacts
```

Các định dạng xuất, theo trang trợ giúp:

- **Docs**: Word, PDF, Markdown, Google Docs.
- **Slides**: PowerPoint, PDF, Google Slides.
- **Design**: tệp .zip, PDF, PowerPoint, trang HTML độc lập.
- **Motion**: MP4.

## Vài điều nên biết

- Artifact ==mặc định là riêng tư==. Chỉ khi bạn bấm Share thì người khác mới xem được.
- Nếu artifact có lưu dữ liệu dùng chung thì người được chia sẻ cũng thấy dữ liệu đó. Hãy kiểm tra trước khi nhập thông tin nhạy cảm.
- Mỗi artifact được lưu tối đa {{dk:artifact.luu-tru}}.
- Trên điện thoại bạn xem và sửa được artifact, nhưng chỉnh quyền chia sẻ thì cần web hoặc máy tính.
- Trên Mac và Windows, bạn có thể cài một artifact thành ứng dụng riêng có cửa sổ và biểu tượng (tính năng beta).

> [!tip] Artifact hay tệp?
> Cần sản phẩm “sống” để sửa tiếp và chia sẻ bằng đường dẫn thì chọn artifact. Cần đúng một tệp Word hay Excel để nộp hoặc gửi đi thì nhờ Claude tạo tệp, xem bài [[tao-va-sua-tep]].

> [!todo]
> Nhờ Claude: *“Tạo một doc kế hoạch học Claude trong 2 tuần cho mình, mỗi ngày 20 phút, dựa trên mục lục sau”* rồi dán mục lục của kho này. Sửa trực tiếp một dòng, sau đó xuất ra PDF.

```trac-nghiem
? Ai xem được artifact bạn vừa tạo?
* Chỉ mình bạn, cho tới khi bạn chia sẻ
- Mọi người dùng Claude
- Mọi người trong danh bạ của bạn
> Artifact mặc định là riêng tư.
? Loại artifact nào có ở gói Free?
- Sheets và Whiteboards
* Docs, Slides và Design
- Motion
> Docs, Slides, Design có ở mọi gói. Sheets, Whiteboards, Data cần gói Pro trở lên. Motion dành cho Team và Enterprise.
```

## Nguồn tham khảo

- [What are artifacts and how do I use them?](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them)
- [Get started with Claude Docs](https://support.claude.com/en/articles/16923645-get-started-with-claude-docs)
- [Get started with Claude Design](https://support.claude.com/en/articles/14604416-get-started-with-claude-design)
- [Share artifacts](https://support.claude.com/en/articles/9547008-share-artifacts)
- [Install an artifact as an app](https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app)
