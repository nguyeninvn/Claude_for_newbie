---
tieu-de: Động não ý tưởng
tom-tat: Nghĩ rộng ra rồi mới thu hẹp lại. Cách dùng Claude để có nhiều ý hơn, lạ hơn, và chọn được ý đáng làm.
thoi-luong: 5
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["ý tưởng", "động não", "brainstorm", "sáng tạo", "phản biện", "whiteboard", "bảng trắng", "chọn ý tưởng"]
---

> [!success]
> - Tách được hai pha: mở rộng và chọn lọc.
> - Có bốn kỹ thuật ép ra ý tưởng lạ.
> - Biết dùng bảng trắng và giọng nói để động não.

## Hai pha, đừng trộn

```luong
tieu-de: Mở trước, khép sau
Mở rộng | Càng nhiều càng tốt, chưa chê ý nào
Gom nhóm | Xếp các ý gần nhau thành cụm
Chọn lọc | Chấm theo tiêu chí bạn đặt ra
Thử nhanh | Biến ý được chọn thành bước đầu tiên làm được ngay
```

Lỗi thường gặp là vừa nghĩ vừa chê. Hãy dặn Claude rõ đang ở pha nào.

## Bốn kỹ thuật ép ý tưởng

```trung-tam
tieu-de: Khi mười ý đầu tiên đều quen quen
tam: Ý tưởng lạ
Ép số lượng | “Cho 30 ý, mười ý cuối phải kỳ quặc”
Đổi vai | “Một đứa trẻ, một đầu bếp, một kỹ sư sẽ giải thế nào?”
Thêm ràng buộc | “Nếu ngân sách bằng không thì sao?”
Lật ngược | “Làm thế nào để việc này chắc chắn thất bại?”
```

```prompt
tieu-de: Pha mở rộng
---
Mình cần ý tưởng cho [vấn đề hoặc mục tiêu]. Bối cảnh: [ai, ngân sách, thời gian, điều đã thử].
Ở lượt này chỉ mở rộng, chưa đánh giá. Cho mình 25 ý, mỗi ý một dòng:
- 10 ý an toàn, dễ làm.
- 10 ý táo bạo hơn.
- 5 ý kỳ quặc, có thể không khả thi nhưng gợi ra hướng mới.
```

```prompt
tieu-de: Pha chọn lọc
---
Từ danh sách trên, hãy gom thành các nhóm rồi chấm từng nhóm theo 3 tiêu chí, mỗi tiêu chí từ 1 đến 5: [tác động], [công sức], [mức độ mới lạ].
Trình bày bằng bảng. Chọn ra 3 ý đáng thử nhất và nói rõ lý do.
Với mỗi ý được chọn, nêu rủi ro lớn nhất và một việc mình làm được trong 2 giờ để thử.
```

## Đổi không gian động não

- **Bảng trắng**: với gói Pro trở lên, Claude Whiteboards (beta) cho bạn một bảng chung để bày ý, kéo thả và gom nhóm cùng người khác.
- **Giọng nói**: nói ý tưởng ra khi đang đi bộ, nhờ Claude hỏi ngược lại. Xem bài [[giong-noi]].
- **Sơ đồ ngay trong chat**: nhờ *“vẽ sơ đồ quan hệ giữa các ý này”* để thấy cấu trúc.

> [!tip]
> Ý tưởng hay nhất thường nằm ở nửa sau danh sách, khi những ý hiển nhiên đã cạn. Đừng dừng ở mười ý đầu.

> [!todo]
> Chọn một vấn đề nhỏ bạn đang bí (quà sinh nhật, tên cho một dự án, cách tổ chức buổi họp lớp). Chạy pha mở rộng, rồi pha chọn lọc.

```trac-nghiem
? Vì sao nên tách pha mở rộng và pha chọn lọc?
* Vì đánh giá quá sớm làm tắt những ý lạ trước khi chúng kịp thành hình
- Vì Claude không làm hai việc cùng lúc được
- Để tốn ít hạn mức hơn
> Chê sớm khiến danh sách chỉ còn những ý an toàn.
? Kỹ thuật “lật ngược” nghĩa là gì?
- Viết ngược câu hỏi
* Hỏi làm thế nào để thất bại, rồi đảo lại để tìm điều cần tránh và điều cần làm
- Nhờ Claude phản đối mọi ý
> Nghĩ về cách thất bại thường dễ hơn, và làm lộ ra các điều kiện thành công.
```

## Nguồn tham khảo

- [Get started with Claude Whiteboards](https://support.claude.com/en/articles/18324319-get-started-with-claude-whiteboards)
- [Visual and interactive content](https://support.claude.com/en/articles/13641943-visual-and-interactive-content)
- [What are some things I can use Claude for?](https://support.claude.com/en/articles/7996845-what-are-some-things-i-can-use-claude-for)
