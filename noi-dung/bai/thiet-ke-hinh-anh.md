---
tieu-de: Thiết kế, hình ảnh và video ngắn: Claude làm được gì
tom-tat: Claude không vẽ ảnh như các công cụ tạo ảnh, nhưng làm được sơ đồ, bản thiết kế, trang giới thiệu và cả video giải thích. Biết đúng khả năng để nhờ đúng việc.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["thiết kế", "hình ảnh", "tạo ảnh", "sơ đồ", "biểu đồ", "claude design", "mockup", "video", "motion", "poster"]
---

> [!success]
> - Biết Claude tạo được loại hình ảnh nào và không tạo được loại nào.
> - Dùng được Claude Design cho một sản phẩm trực quan.
> - Biết nhờ Claude nhận xét thiết kế của mình.

## Sự thật cần biết trước

Theo trang trợ giúp, Claude ==không tạo ảnh chụp hay tranh minh họa== theo kiểu các công cụ tạo ảnh. Thứ Claude làm là dựng hình bằng mã: sơ đồ, biểu đồ, giao diện, bố cục.

| Bạn cần | Claude có làm được không |
|---|---|
| Ảnh chân thực, tranh vẽ nghệ thuật | Không. Hãy dùng công cụ chuyên tạo ảnh |
| Sơ đồ, biểu đồ, hình minh họa tương tác | Có, ngay trong cuộc trò chuyện |
| Poster, trang một mặt, landing page, mockup ứng dụng | Có, bằng Claude Design |
| Video giải thích có chuyển động | Có, bằng Claude Motion (beta, gói Team và Enterprise) |
| Nhận xét một thiết kế bạn tải lên | Có |

## Sơ đồ và biểu đồ ngay trong chat

Chỉ cần nhờ bằng động từ “vẽ”, “minh họa”, “lập sơ đồ”:

- *“Vẽ sơ đồ quy trình xử lý đơn hàng từ lúc khách đặt tới lúc giao.”*
- *“Minh họa vòng tuần hoàn của nước cho học sinh lớp 5.”*
- *“Vẽ biểu đồ cột từ bảng số liệu này.”*

Hình hiện ngay trong cuộc trò chuyện, bạn hỏi tiếp và yêu cầu chỉnh được. Tính năng này đang ở giai đoạn beta trên web và máy tính.

## Claude Design

**Claude Design** tạo sản phẩm trực quan qua trò chuyện, hiện trên một khung vẽ bên cạnh. Có ở mọi gói.

```luong
tieu-de: Làm việc với Claude Design
Mô tả sản phẩm | Hoặc bấm Output rồi chọn Design
Góp ý trên khung vẽ | Bấm vào một phần và nói điều muốn đổi
Sửa trực tiếp | Kéo, đổi kích thước, căn chỉnh
Xuất hoặc chia sẻ | Tệp .zip, PDF, PowerPoint, HTML, hoặc gửi sang công cụ thiết kế khác
```

```prompt
tieu-de: Trang giới thiệu một mặt
---
Thiết kế một trang giới thiệu một mặt (one-pager) khổ A4 cho [sản phẩm hoặc dịch vụ].
Người xem: [ai]. Sau khi xem, mình muốn họ [hành động].
Nội dung: [tiêu đề], [3 lợi ích chính], [giá hoặc ưu đãi], [cách liên hệ].
Phong cách: [tối giản, hai màu chủ đạo là ..., chữ dễ đọc].
Không dùng ảnh người thật. Chỗ nào cần ảnh sản phẩm thì để khung trống ghi chú kích thước.
```

Nếu tổ chức của bạn có hệ thống thiết kế riêng (màu, phông chữ, thành phần), Claude Design dùng được nó để sản phẩm đúng nhận diện thương hiệu.

## Nhờ nhận xét thiết kế của bạn

```prompt
tieu-de: Phản biện một thiết kế
khi-dung: Đính kèm ảnh chụp thiết kế của bạn.
---
Đây là [poster / slide / giao diện] mình tự làm cho [mục đích, người xem].
Nhận xét như một nhà thiết kế có kinh nghiệm:
1. Mắt người xem sẽ đi theo thứ tự nào? Có đúng thứ tự mình muốn không?
2. 3 điểm làm thiết kế khó đọc hoặc rối.
3. 3 sửa đổi nhỏ mang lại khác biệt lớn nhất.
Nói thẳng, không cần khen xã giao.
```

> [!warning] Bản quyền hình ảnh
> Đừng nhờ sao chép logo, nhân vật hay tác phẩm của người khác. Với thiết kế dùng cho kinh doanh, hãy tự bảo đảm quyền sử dụng mọi ảnh và phông chữ đưa vào.

> [!todo]
> Nhờ Claude Design làm một tấm thiệp mời hoặc một trang giới thiệu cho việc bạn sắp tổ chức. Sửa ít nhất 3 lần bằng cách bấm thẳng vào phần muốn đổi.

```trac-nghiem
? Bạn cần một bức ảnh chân thực về bãi biển lúc hoàng hôn. Claude có tạo được không?
- Có, bằng Claude Design
* Không, Claude không tạo ảnh chụp hay tranh minh họa kiểu đó
- Có, nhưng chỉ ở gói Max
> Claude dựng hình bằng mã: sơ đồ, biểu đồ, bố cục, giao diện. Ảnh chân thực cần công cụ khác.
? Claude Design có ở gói nào?
* Mọi gói, kể cả Free
- Chỉ gói Pro trở lên
- Chỉ Team và Enterprise
> Design, Docs và Slides có ở mọi gói.
```

## Nguồn tham khảo

- [Can Claude produce images?](https://support.claude.com/en/articles/9002504-can-claude-produce-images)
- [Get started with Claude Design](https://support.claude.com/en/articles/14604416-get-started-with-claude-design)
- [Custom visuals in chat and Cowork](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)
- [Get started with Claude Motion](https://support.claude.com/en/articles/17454997-get-started-with-claude-motion)
