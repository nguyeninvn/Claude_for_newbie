---
tieu-de: Skills và Plugins: công thức nghề cho Claude
tom-tat: Skill dạy Claude làm một loại việc theo đúng cách của bạn. Plugin gói nhiều skill và kết nối lại thành một bộ dùng ngay.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["skill", "kỹ năng", "plugin", "customize", "quy trình", "mẫu", "tự động", "marketplace"]
---

> [!success]
> - Hiểu skill là gì và khác Project, Connector ở đâu.
> - Biết bật skill có sẵn và hình dung được một skill tự viết.
> - Biết plugin là gì và cài ở đâu.

## Skill là gì

**Skill** là một thư mục gồm chỉ dẫn, đôi khi kèm mẫu và đoạn mã, mà Claude ==chỉ mở ra khi việc đang làm cần tới==. Hãy hình dung một cuốn sổ công thức để trên kệ: nấu món nào thì lấy đúng trang đó, không phải đọc cả cuốn. Nhờ vậy mặt bàn ngữ cảnh không bị chật.

Skills có ở mọi gói, với điều kiện tính năng tạo tệp và chạy mã đang bật.

## Bốn nguồn skill

| Loại | Ai làm | Ví dụ |
|---|---|---|
| **Skill của Anthropic** | Anthropic, tự kích hoạt khi cần | Xử lý Excel, Word, PowerPoint, PDF |
| **Skill tự viết** | Bạn | “Viết bài đăng theo giọng thương hiệu” |
| **Skill của tổ chức** | Quản trị viên gói Team, Enterprise | “Mẫu báo cáo tuần của công ty” |
| **Skill của đối tác** | Notion, Figma, Atlassian... | Dùng công cụ của họ đúng cách |

## Skill khác gì các thứ na ná

```trung-tam
tieu-de: Bốn cách đưa hiểu biết cho Claude
tam: Claude
Instructions | Luôn áp dụng, cho mọi cuộc trò chuyện
Project | Kiến thức nền, luôn có mặt trong một dự án
Skill | Cách làm một loại việc, chỉ mở khi cần
Connector | Đường nối tới ứng dụng và dữ liệu của bạn
```

Skill và connector hay đi cùng nhau: connector cho Claude ==quyền truy cập== một công cụ, skill dạy Claude ==cách dùng công cụ đó cho khéo==.

## Bật và dùng skill

1. Bấm **Customize** ở thanh bên, chọn **Skills**.
2. Bấm dấu cộng, chọn **Browse skills** để mở thư mục.
3. Cài skill bạn cần. Claude sẽ tự dùng khi việc phù hợp, hoặc bạn gọi bằng dấu `/` kèm tên skill.

## Một skill tự viết trông thế nào

Skill đơn giản chỉ là một tệp chữ viết bằng Markdown, không cần lập trình. Phần mô tả ở đầu rất quan trọng vì Claude dựa vào đó để quyết định khi nào dùng.

```
---
name: bien-ban-hop
description: Dùng khi cần viết biên bản cuộc họp từ ghi chú hoặc bản ghi lời nói.
---

# Cách viết biên bản họp của nhóm mình

1. Dòng đầu: tên cuộc họp, ngày, người tham dự.
2. Mục “Đã quyết định”: mỗi quyết định một dòng, viết thành câu khẳng định.
3. Mục “Việc cần làm”: bảng 3 cột gồm việc, người phụ trách, hạn chót.
4. Mục “Còn bỏ ngỏ”: câu hỏi chưa có lời đáp.
Không chép lại diễn biến tranh luận. Tổng độ dài dưới một trang.
```

Bạn có thể nhờ chính Claude: *“Giúp mình viết một skill để mỗi lần viết biên bản họp đều theo mẫu này.”*

## Plugin: cả bộ trong một gói

**Plugin** gói nhiều skill, connector và trợ lý con vào một bộ, để bạn có sẵn bộ đồ nghề cho một vai trò ngay từ cuộc trò chuyện đầu tiên. Plugin dùng được ở các gói trả phí.

1. Mở **Customize**, vào thẻ **Plugins**, chọn **Discover**.
2. Chọn plugin, bấm **Add**.

Anthropic có sẵn plugin cho bán hàng, tài chính, pháp lý, marketing, nhân sự, kỹ thuật. Ngoài ra còn plugin do đối tác làm.

> [!warning] Chỉ cài từ nguồn bạn tin
> Skill và plugin có thể chứa mã chạy được. Một skill độc hại có thể khiến Claude làm điều bạn không muốn. Hãy cài từ thư mục chính thức hoặc từ người bạn biết rõ, và xem qua nội dung trước khi bật.

> [!todo]
> Nghĩ tới một việc bạn làm đi làm lại theo cùng một khuôn. Viết ra 5 dòng mô tả cách làm, rồi nhờ Claude biến nó thành một skill.

```trac-nghiem
? Điểm khác chính giữa Skill và Project là gì?
* Kiến thức trong Project luôn có mặt trong dự án, còn Skill chỉ được mở khi việc cần tới
- Skill chỉ dành cho lập trình viên
- Project dùng được ở mọi nơi, Skill chỉ dùng trong một cuộc trò chuyện
> Skill là “cách làm” được nạp theo nhu cầu và dùng ở mọi nơi. Project là “kiến thức nền” của một không gian làm việc.
? Vì sao cần cẩn thận khi cài skill từ nguồn lạ?
- Vì skill làm chậm máy tính
* Vì skill có thể chứa mã chạy được và chỉ dẫn độc hại
- Vì mỗi tài khoản chỉ cài được 3 skill
> Chỉ dùng skill từ nguồn đáng tin và xem nội dung trước khi bật.
```

## Nguồn tham khảo

- [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills)
- [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- [Use plugins in Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
- [Browse skills, connectors, and plugins in one directory](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory)
