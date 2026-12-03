---
tieu-de: Nghiên cứu thị trường và đối thủ
tom-tat: Dùng Research để có bức tranh ban đầu trong một buổi chiều thay vì một tuần, và biết phần nào vẫn phải tự kiểm chứng.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["nghiên cứu thị trường", "đối thủ", "cạnh tranh", "khách hàng", "khảo sát", "research", "SWOT"]
---

> [!success]
> - Viết được đề bài nghiên cứu đối thủ.
> - Biết dùng Claude để chuẩn bị khảo sát và phân tích phản hồi.
> - Phân biệt dữ kiện có nguồn với giả thuyết.

## Quy trình

```luong
tieu-de: Từ câu hỏi tới bản ghi nhớ
Câu hỏi quyết định | Mình cần quyết định điều gì sau nghiên cứu này
Research | Giao đề bài rõ, nguồn ưu tiên, hình thức báo cáo
Kiểm chứng | Mở nguồn của các con số then chốt
Lấp chỗ trống | Hỏi khách thật, xem số liệu nội bộ
Bản ghi nhớ | Một trang: phát hiện, bằng chứng, đề xuất
```

```prompt
tieu-de: So sánh đối thủ
khi-dung: Dùng với Research, cần gói trả phí. Xem bài về tìm web và Research.
---
Hãy nghiên cứu các đối thủ của [sản phẩm hoặc dịch vụ của mình] tại [thị trường].
Mình cần quyết định: [có nên giảm giá / mở thêm kênh / thêm tính năng gì].

Với mỗi đối thủ chính (tối đa 5): sản phẩm, giá công khai, nhóm khách nhắm tới, điểm mạnh, điểm khách hay phàn nàn.
Trình bày bằng bảng so sánh, sau đó nêu 3 khoảng trống trên thị trường.
Mỗi con số phải kèm đường dẫn nguồn và ngày. Thông tin nào không tìm thấy thì ghi “không tìm thấy”, đừng ước lượng.
Tách riêng phần dữ kiện có nguồn và phần nhận định của bạn.
```

## Hiểu khách hàng

```prompt
tieu-de: Soạn bảng hỏi khảo sát
---
Mình muốn khảo sát [khách đã mua hàng] để hiểu [vì sao họ không mua lần hai].
Soạn 8 câu hỏi: 5 câu chọn đáp án, 3 câu mở. Tránh câu hỏi dẫn dắt và câu hỏi gộp hai ý.
Với mỗi câu, giải thích ngắn nó giúp mình quyết định điều gì. Câu nào không giúp quyết định gì thì bỏ.
```

```prompt
tieu-de: Phân tích phản hồi của khách
khi-dung: Đính kèm tệp phản hồi sau khi đã bỏ tên và số điện thoại.
---
Đây là [200] phản hồi của khách hàng. Hãy:
1. Nhóm thành các chủ đề, đếm số phản hồi trong mỗi chủ đề.
2. Với mỗi chủ đề, trích 2 câu tiêu biểu, giữ nguyên văn.
3. Chỉ ra 3 việc nên làm trước, xếp theo số khách bị ảnh hưởng.
Đừng suy diễn cảm xúc mà khách không viết ra.
```

## Giả thuyết phải được gọi là giả thuyết

Bạn có thể nhờ Claude phác “chân dung khách hàng” để có điểm khởi đầu. Nhưng đó là ==giả thuyết do mô hình dựng==, chưa phải dữ liệu. Hãy ghi rõ như vậy trong tài liệu và đi kiểm chứng với khách thật.

> [!warning]
> Quy mô thị trường, thị phần, tốc độ tăng trưởng là những con số Claude dễ đưa sai nhất, và nguồn trên mạng cũng hay mâu thuẫn. Con số nào quyết định một khoản đầu tư thì phải lần tới báo cáo gốc.

> [!todo]
> Viết ra một quyết định kinh doanh hoặc công việc bạn đang phân vân. Biến nó thành đề bài Research theo mẫu ở trên.

```trac-nghiem
? Vì sao nên bắt đầu nghiên cứu bằng “câu hỏi quyết định”?
* Để chỉ thu thập những thông tin thật sự giúp ra quyết định
- Vì Research yêu cầu như vậy
- Để báo cáo dài hơn
> Không có câu hỏi quyết định, nghiên cứu dễ thành một đống thông tin thú vị mà vô dụng.
? “Chân dung khách hàng” do Claude phác ra nên được coi là gì?
- Dữ liệu thị trường
* Giả thuyết cần kiểm chứng với khách thật
- Kết quả khảo sát
> Nó hữu ích để khởi đầu, nhưng chưa có khách hàng thật nào đứng sau.
```

## Nguồn tham khảo

- [Use research on Claude](https://support.claude.com/en/articles/11088861-use-research-on-claude)
- [When should I use web search, extended thinking, and research?](https://support.claude.com/en/articles/11095361-when-should-i-use-web-search-extended-thinking-and-research)
