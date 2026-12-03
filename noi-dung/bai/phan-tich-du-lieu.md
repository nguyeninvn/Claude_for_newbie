---
tieu-de: Phân tích dữ liệu và bảng tính
tom-tat: Đưa một tệp Excel hay CSV, hỏi bằng lời thường và nhận về con số, biểu đồ, nhận định. Kèm cách kiểm tra để không tin nhầm.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["dữ liệu", "phân tích", "excel", "csv", "biểu đồ", "bảng tính", "thống kê", "sheets", "claude data", "dashboard"]
---

> [!success]
> - Biết quy trình năm bước để phân tích một tệp dữ liệu.
> - Biết cách kiểm tra con số Claude đưa ra.
> - Biết các công cụ dữ liệu của Claude và khi nào dùng cái nào.

## Vì sao Claude tính được

Khi bạn đưa một tệp dữ liệu, Claude không “nhẩm” mà ==viết mã và chạy mã== trong môi trường cách ly để tính. Vì thế kết quả trên dữ liệu thật đáng tin hơn nhiều so với việc nhờ nó ước lượng trong đầu. Xem lại bài [[tao-va-sua-tep]].

```luong
tieu-de: Năm bước cho một tệp dữ liệu mới
Làm quen | Có những cột nào, bao nhiêu dòng, giai đoạn nào
Làm sạch | Ô trống, dòng trùng, định dạng lệch
Đặt câu hỏi | Từ câu hỏi kinh doanh, không phải từ công thức
Vẽ và diễn giải | Biểu đồ kèm nhận định bằng lời
Kiểm tra | Đối chiếu vài con số với bản gốc
```

```prompt
tieu-de: Làm quen với một tệp dữ liệu
khi-dung: Đính kèm tệp Excel hoặc CSV.
---
Đây là dữ liệu [bán hàng 6 tháng của cửa hàng mình]. Trước khi phân tích, hãy:
1. Mô tả từng cột: tên, kiểu dữ liệu, ví dụ giá trị.
2. Báo các vấn đề chất lượng: ô trống, dòng trùng, giá trị bất thường, định dạng ngày không thống nhất.
3. Đề xuất cách xử lý từng vấn đề và hỏi mình trước khi sửa.
Chưa rút ra kết luận nào.
```

```prompt
tieu-de: Hỏi câu hỏi kinh doanh
---
Từ dữ liệu này, mình muốn biết: [sản phẩm nào đang kéo doanh thu xuống trong 2 tháng gần nhất, và vì sao].
Hãy nêu cách bạn sẽ tính trước khi tính. Sau đó đưa kết quả kèm một biểu đồ, và diễn giải bằng 3 câu cho người không rành số liệu.
Nói rõ điều gì dữ liệu này không trả lời được.
```

## Kiểm tra con số

```trung-tam
tieu-de: Bốn cách tự kiểm tra, mỗi cách một phút
tam: Con số của Claude
Hỏi cách tính | “Bạn đã lọc và cộng những dòng nào?”
Đối chiếu tổng | So tổng với con số bạn đã biết chắc
Xem dòng mẫu | “Cho xem 5 dòng bạn dùng để ra con số này”
Tính lại một ý | Tự tính bằng tay một trường hợp nhỏ
```

## Chọn công cụ

| Bạn cần | Dùng | Gói |
|---|---|---|
| Hỏi nhanh trên một tệp, lấy biểu đồ | Tải tệp vào cuộc trò chuyện | Mọi gói |
| Bảng tính để nhập liệu và tính tiếp cùng Claude | **Claude Sheets** (beta) | Pro trở lên |
| Dashboard từ nguồn dữ liệu đã kết nối | **Claude Data** | Pro trở lên |
| Làm ngay trong tệp Excel đang mở | **Claude for Excel** | Gói trả phí |
| Tệp Excel hoàn chỉnh để gửi đi | Nhờ Claude tạo tệp .xlsx | Mọi gói |

> [!warning] Dữ liệu của người khác
> Bảng lương, danh sách khách hàng, hồ sơ bệnh nhân là dữ liệu cá nhân. Trước khi tải lên, hãy bỏ hoặc mã hóa các cột định danh (tên, số điện thoại, căn cước) và chắc rằng công ty cho phép.

> [!todo]
> Xuất lịch sử chi tiêu hoặc một bảng số liệu bất kỳ của bạn ra CSV. Chạy hai prompt ở trên, rồi tự kiểm tra một con số bằng tay.

```trac-nghiem
? Vì sao kết quả tính trên tệp dữ liệu đáng tin hơn việc hỏi Claude nhẩm một phép tính dài?
* Vì với tệp dữ liệu, Claude viết và chạy mã để tính thật
- Vì tệp dữ liệu làm Claude tập trung hơn
- Không khác gì nhau
> Chạy mã cho ra kết quả tính toán thật, thay vì con số được “đoán cho hợp lý”.
? Cách kiểm tra nào hợp lý trước khi đưa một con số vào báo cáo?
- Hỏi Claude “chắc chưa?”
* Hỏi cách tính, xem dòng mẫu và đối chiếu tổng với con số đã biết
- Tạo lại câu trả lời ba lần
> Kiểm chứng cần thông tin độc lập: cách tính, dữ liệu gốc, con số bạn đã biết chắc.
```

## Nguồn tham khảo

- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- [Get started with Claude Sheets](https://support.claude.com/en/articles/18324300-get-started-with-claude-sheets)
- [Get started with Claude Data](https://support.claude.com/en/articles/17454700-get-started-with-claude-data)
- [Bảng giá Claude](https://claude.com/pricing) (tính năng theo gói)
