---
tieu-de: Tự động hóa việc lặp lại
tom-tat: Ghép bốn mảnh đã học thành một dây chuyền: Project giữ bối cảnh, Skill giữ cách làm, Connector mở cửa dữ liệu, tác vụ theo lịch bấm giờ.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["tự động hóa", "quy trình", "workflow", "lặp lại", "dây chuyền", "skill", "lịch", "connector", "tiết kiệm thời gian"]
---

> [!success]
> - Nhận ra việc nào đáng tự động hóa.
> - Ghép được bốn mảnh thành một dây chuyền.
> - Biết tăng dần mức tự động một cách an toàn.

## Bốn mảnh ghép

```trung-tam
tieu-de: Mỗi mảnh trả lời một câu hỏi
tam: Một dây chuyền
Project | Bối cảnh: việc này là gì, cho ai
Skill | Cách làm: các bước và khuôn mẫu
Connector | Nguyên liệu: lấy dữ liệu ở đâu, đặt kết quả ở đâu
Tác vụ theo lịch | Thời điểm: khi nào chạy
```

## Việc nào đáng tự động hóa

Một việc là ứng viên tốt khi có đủ ba dấu hiệu:

1. **Lặp lại** ít nhất mỗi tuần một lần.
2. **Có khuôn**: lần nào cũng đi qua các bước giống nhau.
3. **Kiểm tra được**: bạn nhìn kết quả là biết đúng hay sai.

Việc cần phán đoán tinh tế, việc có hậu quả lớn khi sai, việc mỗi lần một khác thì nên để bạn làm, Claude chỉ hỗ trợ.

## Ba dây chuyền mẫu

| Dây chuyền | Project | Skill | Connector | Lịch |
|---|---|---|---|---|
| **Báo cáo tuần** | Mục tiêu của nhóm, mẫu báo cáo | “Viết báo cáo tuần” | Công cụ quản lý việc, Drive | Thứ Sáu 16:00 |
| **Tổng hợp hóa đơn** | Danh mục chi phí | “Trích hóa đơn vào bảng” | Thư mục trên máy | Ngày 1 hằng tháng |
| **Điểm tin ngành** | Lĩnh vực và đối thủ cần theo dõi | “Viết bản tin 5 mục” | Tìm web | Mỗi sáng 7:00 |

## Tăng mức tự động từng nấc

```bac
tieu-de: Đừng nhảy thẳng lên nấc cuối
truc: Chỉ lên nấc tiếp khi nấc hiện tại đã chạy ổn vài lần
Làm tay cùng Claude | Bạn dán dữ liệu, Claude làm theo prompt | Nấc 1
Đóng gói thành Skill | Một câu lệnh là ra kết quả đúng khuôn | Nấc 2
Nối dữ liệu | Claude tự lấy nguyên liệu qua connector | Nấc 3
Chạy theo lịch | Kết quả chờ sẵn, bạn chỉ duyệt | Nấc 4
```

```prompt
tieu-de: Nhờ Claude thiết kế dây chuyền cho bạn
---
Mình muốn tự động hóa việc sau: [mô tả việc, tần suất, mất bao lâu mỗi lần].
Các bước mình đang làm bằng tay: [liệt kê].
Dữ liệu nằm ở: [ứng dụng, thư mục]. Kết quả cần đặt ở: [nơi nhận].

Hãy đề xuất một dây chuyền dùng Project, Skill, Connector và tác vụ theo lịch của Claude:
1. Mỗi mảnh làm gì.
2. Bước nào vẫn nên để mình duyệt tay, và vì sao.
3. Điều gì có thể hỏng, và dấu hiệu nhận biết.
4. Kế hoạch chạy thử trong 2 tuần trước khi tin tưởng.
```

## Ví dụ ngay trong kho này

Chính kho tư liệu bạn đang đọc là một dây chuyền như vậy: bối cảnh và quy tắc nằm trong một Project, cách làm nằm trong một bản quy trình, nguyên liệu là các trang chính thức của Anthropic, và một tác vụ theo lịch chạy mỗi ngày. Trang [[gioi-thieu]] mô tả từng bước.

> [!warning]
> Tự động hóa nhân bản cả cái đúng lẫn cái sai. Một lỗi trong lời dặn sẽ lặp lại mỗi lần chạy. Hãy đọc kết quả định kỳ và giữ bước duyệt tay cho mọi thứ gửi ra ngoài.

> [!todo]
> Chọn một việc đạt cả ba dấu hiệu. Dùng prompt ở trên để có bản thiết kế, rồi làm nấc 1 và nấc 2 trong tuần này.

```trac-nghiem
? Trong một dây chuyền, Skill đảm nhận phần nào?
- Lấy dữ liệu từ ứng dụng
* Cách làm: các bước và khuôn mẫu của công việc
- Thời điểm chạy
> Connector lo nguyên liệu, lịch lo thời điểm, Project lo bối cảnh, Skill lo cách làm.
? Vì sao nên tăng mức tự động từng nấc?
* Để phát hiện lỗi khi còn ở quy mô nhỏ, trước khi nó tự lặp lại hằng ngày
- Vì Claude giới hạn số tác vụ
- Để tiết kiệm hạn mức
> Mỗi nấc là một lần kiểm chứng. Lỗi ở nấc 1 sửa trong một phút, lỗi ở nấc 4 lặp lại mỗi ngày.
```

## Nguồn tham khảo

- [Schedule recurring tasks in Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)
- [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills)
- [Use connectors to extend Claude's capabilities](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)
- [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)
