---
tieu-de: Tự làm trang web và công cụ nhỏ, không cần biết code
tom-tat: Máy tính chia tiền, trang trắc nghiệm, bảng theo dõi thói quen. Bạn mô tả, Claude dựng, bạn dùng thử và sửa bằng lời.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["web", "ứng dụng", "app", "công cụ", "không cần code", "artifact", "html", "trang web", "tự làm"]
---

> [!success]
> - Biết loại công cụ nhỏ nào Claude dựng được trong vài phút.
> - Mô tả được yêu cầu để Claude dựng đúng.
> - Biết chia sẻ, cài đặt và khi nào cần bước lên Claude Code.

## Claude dựng được gì

Trong nhóm artifact có loại “trang tự dựng”: trang web một trang, sơ đồ, dashboard, công cụ tương tác nhỏ. Có ở mọi gói.

```trung-tam
tieu-de: Vài ý tưởng làm được trong một buổi tối
tam: Công cụ nhỏ
Máy tính chuyên dụng | Chia tiền đi chơi, tính lãi vay, đổi đơn vị nấu ăn
Trang học tập | Trắc nghiệm tương tác, thẻ ghi nhớ lật được
Bảng theo dõi | Thói quen, chi tiêu, tiến độ đọc sách
Trang giới thiệu | Thiệp mời, hồ sơ cá nhân, thực đơn quán
Trò chơi nhỏ | Đố vui, ghép từ, bốc thăm
Công cụ công việc | Tạo chữ ký email, bảng báo giá nhanh
```

## Mô tả để Claude dựng đúng

```prompt
tieu-de: Đặt hàng một công cụ nhỏ
---
Hãy làm một công cụ web một trang để [chia tiền sau buổi đi ăn chung].

Người dùng: [mình và nhóm bạn, dùng trên điện thoại].
Cần làm được:
1. [Nhập tên từng người và số tiền họ đã trả]
2. [Tính mỗi người phải trả hoặc được nhận lại bao nhiêu]
3. [Gợi ý số lần chuyển khoản ít nhất để hòa]
Trông thế nào: [đơn giản, chữ to, nút lớn dễ bấm].
Trước khi làm, nêu những giả định bạn đang dùng. Làm xong, hướng dẫn mình thử với một ví dụ có số cụ thể.
```

## Sửa bằng lời

```hoi-thoai
tieu-de: Dùng thử rồi góp ý, như với một người thợ
ban: Dùng được rồi. Nhưng trên điện thoại ô nhập tiền hơi nhỏ, và mình muốn số tiền hiện có dấu chấm ngăn hàng nghìn.
claude: [Đang cập nhật artifact]
Mình đã phóng to các ô nhập và định dạng tiền theo kiểu 150.000. Bạn thử lại với ví dụ lúc nãy xem tổng có còn khớp không nhé.
ban: Khớp. Thêm nút “chép kết quả” để mình dán vào nhóm chat.
```

Mỗi lượt chỉ nên yêu cầu một hai thay đổi, và ==thử lại sau mỗi lượt==. Khi thấy lỗi, hãy tả điều bạn làm, điều bạn mong thấy và điều thực sự xảy ra.

## Chia sẻ và cài đặt

- **Chia sẻ**: bấm Share để gửi đường dẫn cho người khác dùng.
- **Lưu dữ liệu**: một artifact có thể lưu dữ liệu, tối đa {{dk:artifact.luu-tru}}. Dữ liệu dùng chung thì người được chia sẻ cũng thấy.
- **Cài thành ứng dụng**: trên Mac và Windows, bạn có thể cài artifact thành một ứng dụng có cửa sổ và biểu tượng riêng (beta).
- **Mang đi nơi khác**: bạn có thể xin tệp HTML để tự đặt lên trang web của mình.

## Khi nào cần bước lên Claude Code

Artifact hợp với công cụ một trang. Khi bạn cần nhiều trang, cần tài khoản người dùng, cần cơ sở dữ liệu riêng hoặc muốn tự vận hành trên máy chủ của mình, đó là lúc xem bài [[claude-code-nhap-mon]].

> [!warning]
> Đừng nhập dữ liệu nhạy cảm vào một công cụ đã chia sẻ công khai. Và đừng dựng trang giả mạo một tổ chức có thật, dù chỉ để thử.

> [!todo]
> Chọn một ý tưởng ở sơ đồ trên, hoặc một việc tính toán bạn hay làm. Dùng prompt “đặt hàng” và sửa qua ít nhất 3 lượt.

```trac-nghiem
? Khi công cụ Claude dựng bị lỗi, cách báo lỗi nào giúp sửa nhanh nhất?
- “Nó không chạy”
* Tả điều bạn làm, điều bạn mong thấy và điều thực sự xảy ra
- “Làm lại từ đầu”
> Claude không nhìn thấy màn hình của bạn. Mô tả cụ thể giúp nó tìm đúng chỗ sai.
? Bạn muốn một ứng dụng nhiều trang, có đăng nhập và cơ sở dữ liệu riêng. Nên dùng gì?
- Một artifact trang tự dựng
* Claude Code
- Claude Slides
> Artifact hợp với công cụ một trang. Dự án lớn hơn nên chuyển sang Claude Code.
```

## Nguồn tham khảo

- [What are artifacts and how do I use them?](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them)
- [Share artifacts](https://support.claude.com/en/articles/9547008-share-artifacts)
- [Install an artifact as an app](https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app)
