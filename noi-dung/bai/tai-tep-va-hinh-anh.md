---
tieu-de: Đưa tệp và hình ảnh cho Claude
tom-tat: PDF, Word, Excel, ảnh chụp màn hình, ảnh hóa đơn. Claude đọc được gì, giới hạn ở đâu và hỏi thế nào cho trúng.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["tải tệp", "upload", "pdf", "word", "excel", "hình ảnh", "ảnh chụp", "đính kèm", "giới hạn tệp"]
---

> [!success]
> - Biết ba cách đưa tệp vào cuộc trò chuyện.
> - Nắm các giới hạn về số lượng, dung lượng, số trang.
> - Biết Claude đọc được gì và không đọc được gì trong mỗi loại tệp.

## Ba cách đưa tệp vào

1. Bấm **nút dấu cộng** ở góc dưới bên trái ô nhập, chọn **Add files or photos**.
2. **Kéo thả** tệp vào cửa sổ trò chuyện.
3. **Dán ảnh** từ bộ nhớ tạm, rất tiện với ảnh chụp màn hình.

Tệp có thể đưa vào một cuộc trò chuyện, hoặc vào phần Files của một Project để dùng lại ở nhiều cuộc trò chuyện. Xem bài [[projects]].

## Giới hạn cần biết

```bang-du-kien
ten: gioi-han-tep
```

## Claude “thấy” gì trong tệp của bạn

| Loại | Claude đọc được | Lưu ý |
|---|---|---|
| **PDF tới {{dk:tep.pdf-hinh}}** | Cả chữ lẫn biểu đồ, hình minh họa | Loại tệp nên dùng cho tài liệu có hình |
| **PDF dài hơn** | Chỉ phần chữ | Cần đọc hình thì tách thành tệp nhỏ |
| **Word, TXT và tài liệu khác** | Chỉ phần chữ | Hình nhúng bên trong không được đọc |
| **Ảnh** | Nội dung ảnh, chữ trong ảnh, biểu đồ | Ảnh càng rõ càng tốt |
| **Excel, CSV** | Dữ liệu, và có thể tính toán, vẽ biểu đồ | Tệp XLSX cần bật tính năng tạo tệp và chạy mã |

> [!tip] Ba mẹo nhỏ
> - Khi nhắc tới trang trong PDF, dùng số trang hiển thị trong trình xem PDF, không dùng số in trên trang giấy.
> - Tệp quá lớn thì chia thành nhiều phần.
> - Tài liệu Word có hình quan trọng thì xuất sang PDF trước khi tải lên.

## Hỏi thế nào cho trúng

```hoi-thoai
tieu-de: Từ ảnh chụp tới bảng tính
ban: [Đính kèm: ảnh chụp 6 hóa đơn siêu thị]
Đọc các hóa đơn này và lập bảng gồm ngày, tên cửa hàng, tổng tiền. Thêm một dòng tổng cộng ở cuối. Hóa đơn nào mờ không đọc được thì ghi rõ, đừng đoán.
claude: Mình đọc được 5 trong 6 hóa đơn. Hóa đơn thứ tư bị nhòe ở dòng tổng tiền nên mình để trống và đánh dấu.

| Ngày | Cửa hàng | Tổng tiền |
|---|---|---|
| 03/11 | Siêu thị A | 412.000 đ |
| 09/11 | Cửa hàng B | 187.500 đ |

Bạn có muốn mình xuất bảng này ra tệp Excel không?
```

```prompt
tieu-de: So sánh hai phiên bản tài liệu
khi-dung: Đính kèm hai tệp, ví dụ hợp đồng bản cũ và bản mới.
---
Mình đính kèm hai phiên bản của [loại tài liệu]. Tệp thứ nhất là bản cũ, tệp thứ hai là bản mới.
Hãy lập bảng các điểm khác nhau gồm 4 cột: mục, nội dung bản cũ, nội dung bản mới, thay đổi này có lợi hay bất lợi cho [bên của mình] và vì sao.
Chỉ liệt kê thay đổi về nội dung, bỏ qua thay đổi về trình bày.
```

```prompt
tieu-de: Giải thích một biểu đồ
---
Đây là ảnh chụp một biểu đồ từ [nguồn]. Hãy:
1. Nói biểu đồ đo cái gì, đơn vị là gì.
2. Nêu 3 điều đáng chú ý nhất.
3. Chỉ ra một điều dễ bị hiểu sai khi nhìn biểu đồ này.
Giải thích cho người không chuyên về [lĩnh vực].
```

> [!warning]
> Tệp bạn tải lên trở thành một phần của cuộc trò chuyện. Hãy che thông tin cá nhân của người khác và tôn trọng quy định bảo mật ở nơi bạn làm việc.

> [!todo]
> Chụp ảnh một trang trong cuốn sách hoặc tài liệu đang đọc. Nhờ Claude tóm tắt trang đó thành 3 gạch đầu dòng và giải thích một từ khó.

```trac-nghiem
? Bạn tải lên một tệp Word có nhiều biểu đồ dán bên trong. Claude đọc được gì?
- Tất cả, cả chữ lẫn biểu đồ
* Chỉ phần chữ. Muốn Claude đọc biểu đồ thì nên xuất sang PDF
- Không đọc được gì
> Với tài liệu không phải PDF, Claude chỉ đọc phần chữ. PDF tới 100 trang thì đọc được cả hình.
? Một cuộc trò chuyện nhận được tối đa bao nhiêu tệp?
- 5 tệp
* 20 tệp
- Không giới hạn
> Theo trang trợ giúp: tối đa 20 tệp mỗi cuộc trò chuyện.
```

## Nguồn tham khảo

- [Upload files to Claude](https://support.claude.com/en/articles/8241126-upload-files-to-claude)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
