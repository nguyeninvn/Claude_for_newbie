# Sổ tay biên soạn

Cách viết một bài học, một bản tin và cách dùng các thành phần minh họa. Dành cho người quản trị và cho Claude khi cập nhật kho.

## Kho gồm những gì

| Thư mục, tệp | Vai trò |
|---|---|
| `noi-dung/bai/*.md` | Mỗi bài học một tệp. Tên tệp chính là id của bài |
| `noi-dung/cap-nhat/*.md` | Mỗi bản tin một tệp, tên bắt đầu bằng ngày |
| `noi-dung/muc-luc.json` | Thứ tự phần và bài, lộ trình gợi ý, phạm vi từng phần |
| `noi-dung/du-kien.json` | Con số và bảng hay thay đổi, kèm ngày kiểm chứng và nguồn |
| `noi-dung/thuat-ngu.md` | Từ điển thuật ngữ |
| `noi-dung/trang/*.md` | Trang phụ, ví dụ trang giới thiệu |
| `noi-dung/cau-hinh.json` | Tên kho, địa chỉ website, kênh theo dõi, cách phát hành |
| `giao-dien/` | Khuôn trang, kiểu dáng, tương tác, phông chữ, hình phác |
| `cong-cu/dung.py` | Công cụ dựng website và kiểm tra nội dung |
| `site/` | Website đã dựng. Đây là thứ đưa lên hosting. Không sửa tay |

Thư viện prompt không có tệp riêng: công cụ dựng tự gom mọi khối `prompt` trong các bài.

## Đầu tệp của một bài

```
---
tieu-de: Tên bài, viết như một lời hứa cụ thể
tom-tat: Một hai câu nói bài này giúp gì.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["từ người học hay gõ", "tên tính năng tiếng Anh"]
---
```

- `kiem-chung`: ngày gần nhất nội dung được đối chiếu với nguồn. Đổi mỗi lần soát.
- `cap-nhat`: ngày gần nhất nội dung thật sự thay đổi. Trong 14 ngày sau ngày này, bài mang nhãn “Vừa cập nhật”.
- `tu-khoa` phải là một danh sách JSON hợp lệ, có ngoặc kép.

## Khung của một bài

1. Khung mục tiêu `> [!success]` với 2 hoặc 3 gạch đầu dòng.
2. Ba tới năm mục `##`. Mỗi mục một ý, có ít nhất một thành phần minh họa trong cả bài.
3. Khung thực hành `> [!todo]`: một việc làm được trong 10 phút.
4. Khối `trac-nghiem` với 2 hoặc 3 câu.
5. Mục `## Nguồn tham khảo`: danh sách liên kết tới trang chính thức.

Độ dài nên từ 350 tới 600 chữ, chưa tính prompt mẫu. Không dùng HTML trong bài: công cụ dựng sẽ hiện nó thành chữ thường.

## Định dạng trong dòng

| Viết | Ra |
|---|---|
| `**đậm**` | Chữ đậm. Dùng cho nhãn nút bấm và khái niệm mới |
| `*nghiêng*` | Chữ nghiêng. Dùng cho câu ví dụ |
| `==tô vàng==` | Bút dạ quang. Mỗi mục tối đa một lần |
| `` `mã` `` | Chữ kiểu mã, ví dụ lệnh gõ |
| `[chữ](https://...)` | Liên kết ngoài, tự mở thẻ mới |
| `[[id-bai]]` | Liên kết tới bài khác, hiện tên bài |
| `[[id-bai|chữ hiển thị]]` | Liên kết tới bài khác với chữ tự chọn |
| `[[cap-nhat]]`, `[[lo-trinh]]`, `[[thuat-ngu]]`, `[[thu-vien-prompt]]`, `[[gioi-thieu]]` | Liên kết tới trang riêng |
| `{{dk:gia.pro-thang}}` | Chèn một dữ kiện từ `du-kien.json` |

Liên kết tới bài không tồn tại là lỗi: công cụ dựng sẽ dừng lại.

## Khung ghi chú

Dùng cú pháp callout của Obsidian. Nhãn hiện ra bằng chữ viết tay ở lề.

| Viết | Nhãn | Dùng khi |
|---|---|---|
| `> [!success]` | Mục tiêu | Đầu bài |
| `> [!tip] Tiêu đề` | Mẹo | Cách làm hay |
| `> [!info] Tiêu đề` | Nên biết | Thông tin bên lề |
| `> [!warning] Tiêu đề` | Lưu ý | Điều dễ sai, rủi ro |
| `> [!important]` | Ghi nhớ | Một câu chốt của bài |
| `> [!todo]` | Thực hành | Cuối bài |
| `> [!new] Tiêu đề` | Mới cập nhật | Đánh dấu thay đổi lớn vừa xảy ra |

Mỗi dòng trong khung bắt đầu bằng `> `.

## Các thành phần minh họa

Mỗi thành phần là một khối rào bằng ba dấu huyền, tên thành phần viết ngay sau dấu mở.

### `luong`: sơ đồ quy trình

```luong
tieu-de: Tên sơ đồ
vong: Câu mô tả vòng lặp (bỏ dòng này nếu không lặp)
Tên bước 1 | Mô tả ngắn
Tên bước 2 | Mô tả ngắn
```

Tới 3 bước thì xếp ngang trên màn hình rộng, nhiều hơn thì xếp dọc. Chỉ dùng khi nội dung thật sự là một trình tự.

### `trung-tam`: một trung tâm và các nhánh

```trung-tam
tieu-de: Tên sơ đồ
tam: Chữ ở giữa
Nhánh 1 | Mô tả
Nhánh 2 | Mô tả
```

Nên có 4 hoặc 6 nhánh để hai bên cân nhau.

### `bac`: các bậc tăng dần

```bac
tieu-de: Tên sơ đồ
truc: Chú thích cho chiều tăng
Tên bậc | Mô tả | Nhãn phụ
```

Tối đa 6 bậc. Dùng cho thứ có thứ tự từ thấp tới cao.

### `dong-thoi-gian`: các mốc

```dong-thoi-gian
tieu-de: Tên sơ đồ
Mốc | Tiêu đề | Mô tả
```

### `do`: thanh đo

```do
tieu-de: Tên biểu đồ
Nhãn | 60 | Chú thích
ghi-chu: Nguồn hoặc lưu ý về con số
```

Số từ 0 tới 100. Chỉ dùng với con số có thật và có nguồn. Không dùng để minh họa cảm tính: trường hợp đó hãy dùng `bac`.

### `hoi-thoai`: hội thoại mẫu

```hoi-thoai
tieu-de: Tên ví dụ
ban: Lời của người dùng
claude: Lời của Claude. Viết được nhiều đoạn, danh sách và bảng.
[Đang tìm trong Google Drive]
```

Dòng nằm trọn trong ngoặc vuông hiện thành nhãn hành động hoặc tệp đính kèm. Mọi hội thoại tự mang nhãn “Ví dụ minh họa”. Đừng viết như thể đó là lời trích thật từ Claude.

### `prompt`: bảng đen để chép

```prompt
tieu-de: Tên prompt
khi-dung: Khi nào nên dùng (không bắt buộc)
---
Nội dung prompt. Phần người dùng cần thay đặt trong [ngoặc vuông].
```

Mọi khối `prompt` tự xuất hiện trong trang Thư viện prompt.

### `so-sanh`: chưa tốt và tốt hơn

```so-sanh
chua-tot: Ví dụ chưa tốt
tot: Ví dụ tốt hơn
vi-sao: Giải thích ngắn
```

### `trac-nghiem`: tự kiểm tra

```trac-nghiem
? Câu hỏi
- Lựa chọn sai
* Lựa chọn đúng
- Lựa chọn sai
> Lời giải thích hiện ra sau khi chọn
```

Mỗi câu có đúng một dòng bắt đầu bằng `*`.

### `cay`: chọn nhanh theo câu hỏi

Nội dung là JSON:

```cay
{"tieu-de": "Tên", "bat-dau": "q1", "nut": {
"q1": {"hoi": "Câu hỏi?", "chon": [["Có", "a"], ["Không", "b"]]},
"a": {"ket": "Gợi ý, viết được **đậm** và [[lien-ket]]."},
"b": {"ket": "Gợi ý khác."}
}}
```

### Thành phần lấy từ nơi khác

| Khối | Tác dụng |
|---|---|
| `bang-du-kien` với dòng `ten: mo-hinh` | Chèn một bảng trong `du-kien.json`, tự kèm ngày kiểm chứng và nguồn |
| `the-token` với dòng `cau: ...` | Cắt một câu thành các mảnh để minh họa token |
| `du-doan` với dòng `cau: ...` và các dòng `từ | phần trăm` | Minh họa việc đoán từ tiếp theo |
| `hinh` với dòng `ten: giao-dien-chat` | Chèn một hình phác trong `giao-dien/hinh/` |
| `cong-cu` với dòng `ten: dung-prompt` | Chèn một công cụ tương tác trong `giao-dien/hinh/` |

## Một bản tin

```
---
ngay: 2026-12-01
tieu-de: Tiêu đề nói rõ chuyện gì thay đổi
loai: tinh-nang
muc-do: vua
bai: ["id-bai-lien-quan"]
---
Chuyện gì thay đổi, cho gói nào, nền tảng nào, giai đoạn nào.

Với bạn: tác động tới người học.

Nguồn: [Tên trang](https://...).
```

- `loai`: `mo-hinh`, `tinh-nang`, `goi-gia`, `ung-dung`, `an-toan`, `kho`.
- `muc-do`: `lon`, `vua`, `nho`.
- Bản tin phải có ít nhất một liên kết nguồn (trừ loại `kho`).
- Tên tệp: `NĂM-THÁNG-NGÀY-ten-ngan-khong-dau.md`.

## Một thuật ngữ

Trong `noi-dung/thuat-ngu.md`:

```
## Tên thuật ngữ (tên tiếng Anh nếu có)
Giải thích trong một hai câu, bằng lời thường.
xem: id-bai-1, id-bai-2
```

## Thêm một bài mới

1. Chép `cong-cu/mau/bai-mau.md` thành `noi-dung/bai/<id>.md`. Id chỉ gồm chữ thường không dấu, số và dấu gạch nối.
2. Viết bài.
3. Thêm id vào danh sách `bai` của phần phù hợp trong `noi-dung/muc-luc.json`.
4. Chạy `python3 cong-cu/dung.py` và sửa cho tới khi không còn lỗi.

## Trước khi coi là xong

- [ ] Mọi dữ kiện đều có nguồn chính thức ở cuối bài.
- [ ] Con số hay thay đổi nằm trong `du-kien.json`, không nằm trong bài.
- [ ] Đã nói rõ gói, nền tảng, vùng và giai đoạn của tính năng.
- [ ] Có ít nhất một thành phần minh họa, một khung thực hành, một khối trắc nghiệm.
- [ ] Công cụ dựng chạy xong, không lỗi.
