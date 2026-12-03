---
tieu-de: Claude cho chủ shop và kinh doanh nhỏ
tom-tat: Một người làm bằng năm: viết mô tả sản phẩm, trả lời khách, lên lịch nội dung, đọc phản hồi và tính toán sổ sách đơn giản.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["kinh doanh", "bán hàng", "chủ shop", "cửa hàng", "mô tả sản phẩm", "chăm sóc khách hàng", "bán hàng online", "doanh nghiệp nhỏ"]
---

> [!success]
> - Dựng được một Project làm “trợ lý cửa hàng”.
> - Có sẵn prompt cho năm việc hằng ngày của người bán hàng.
> - Biết những ranh giới không nên vượt.

## Bước một: dựng trợ lý cửa hàng

Tạo một Project (xem bài [[projects]]) và đưa vào những thứ Claude cần biết về cửa hàng:

```trung-tam
tieu-de: Kho kiến thức của một cửa hàng nhỏ
tam: Project “Cửa hàng”
Bảng sản phẩm và giá | Tên, giá, kích cỡ, chất liệu
Chính sách | Đổi trả, vận chuyển, bảo hành
Câu hỏi thường gặp | Và câu trả lời bạn hay dùng
Giọng thương hiệu | Ba bài đăng bạn ưng nhất
```

Thêm chỉ dẫn: luôn dựa vào bảng giá và chính sách trong dự án, không có thì nói là chưa có, không tự bịa.

## Năm việc hằng ngày

```prompt
tieu-de: Mô tả sản phẩm
---
Viết mô tả cho sản phẩm [tên] để đăng lên [sàn / trang cá nhân].
Thông tin thật: [chất liệu, kích thước, màu, giá, điểm khác biệt].
Khách mua thường là [ai], họ lo nhất về [điều gì].
Viết 3 phần: một câu mở gây chú ý, 4 gạch đầu dòng về lợi ích cụ thể, một câu trả lời sẵn cho nỗi lo lớn nhất của khách.
Không dùng lời thổi phồng. Không hứa điều sản phẩm không làm được.
```

```prompt
tieu-de: Trả lời tin nhắn của khách
---
Khách nhắn: “[dán tin nhắn]”
Dựa trên bảng giá và chính sách trong dự án, soạn 2 câu trả lời: một ngắn gọn, một chu đáo hơn.
Nếu khách hỏi điều không có trong tài liệu, hãy soạn câu trả lời xin phép kiểm tra lại, đừng tự đưa ra thông tin.
```

```prompt
tieu-de: Đọc phản hồi của khách
khi-dung: Dán các đánh giá, đã bỏ tên và số điện thoại.
---
Đây là các đánh giá của khách trong tháng. Hãy nhóm theo chủ đề, đếm số lượng, trích nguyên văn 2 câu tiêu biểu mỗi nhóm.
Chỉ ra 1 việc mình sửa được ngay trong tuần này và 1 điều khách khen mà mình nên nói nhiều hơn khi quảng cáo.
```

```prompt
tieu-de: Bảng theo dõi đơn giản
---
Tạo cho mình một tệp Excel theo dõi bán hàng: sheet nhập đơn (ngày, sản phẩm, số lượng, giá bán, giá vốn, phí vận chuyển) và sheet tổng hợp theo tuần (doanh thu, lãi gộp, sản phẩm bán chạy nhất).
Dùng công thức thật để bảng tự cập nhật. Điền sẵn 5 dòng ví dụ.
```

```prompt
tieu-de: Chuẩn bị một đợt khuyến mãi
---
Mình định chạy khuyến mãi [dịp] trong [số ngày] cho [nhóm sản phẩm]. Mục tiêu: [xả hàng tồn / có khách mới / tăng giá trị đơn].
Đề xuất 3 cơ chế khuyến mãi khác nhau. Với mỗi cơ chế: cách tính, ví dụ bằng số với giá của mình, rủi ro làm giảm lãi, và một mẫu bài đăng thông báo.
Giá vốn và giá bán của mình: [dán bảng].
```

## Ranh giới không nên vượt

> [!warning]
> - Không viết đánh giá giả hay lời khen đứng tên khách không có thật.
> - Không đưa ra tuyên bố về công dụng sức khỏe, pháp lý mà bạn không chứng minh được.
> - Không tải lên danh sách khách hàng có tên, số điện thoại, địa chỉ khi chưa che.
> - Con số thuế, kế toán do Claude tính chỉ để tham khảo. Việc chính thức cần người có chuyên môn.

## Tài nguyên chính thức cho doanh nghiệp nhỏ

Anthropic có chương trình riêng cho doanh nghiệp nhỏ với quy trình mẫu, tích hợp và đào tạo, cùng khóa học miễn phí AI Fluency for Small Businesses trên Claude Academy.

> [!todo]
> Tạo Project “Cửa hàng” với bảng giá và chính sách của bạn. Lấy 3 tin nhắn khách hỏi gần đây và thử prompt trả lời.

```trac-nghiem
? Vì sao nên đưa bảng giá và chính sách vào Project trước khi nhờ Claude trả lời khách?
* Để câu trả lời dựa trên thông tin thật của cửa hàng thay vì Claude tự đoán
- Để Claude trả lời nhanh hơn
- Vì Claude không trả lời khách nếu thiếu Project
> Giá và chính sách bị bịa ra trong một tin nhắn gửi khách là rắc rối thật.
? Việc nào KHÔNG nên nhờ Claude?
- Viết mô tả sản phẩm từ thông tin thật
- Nhóm các đánh giá theo chủ đề
* Viết 20 đánh giá năm sao đứng tên khách hàng tưởng tượng
> Đánh giá giả là lừa dối người mua, và có thể vi phạm quy định của sàn lẫn pháp luật.
```

## Nguồn tham khảo

- [Claude for Small Business](https://claude.com/blog/claude-for-small-business-launches-new-workflows-integrations-and-training-programs), blog của Claude, 15/09/2026
- [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects)
- [Claude Academy](https://academy.claude.com/), khóa AI Fluency for Small Businesses
