
1. Phân tích đầu vào và đầu ra

1.1. Đầu vào

- Chiều dài dãy kệ n (mét).
- Lựa chọn chức năng trên menu chính.

Giới hạn chiều dài:
- Chức năng 1: từ 1 đến 1.000 mét.
- Chức năng 2: từ 1 đến 30 mét.
- Chức năng 3: từ 1 đến 8 mét.
- Chức năng 4: không cần nhập dữ liệu, tự đo với n = 20, 24, 28.

1.2. Đầu ra

|cn | Đầu ra |
|---|---|
| 1 | Số cách xếp một dãy kệ |
| 2 | Số lời gọi của thuật toán đệ quy không nhớ |
| 3 | Danh sách các cách xếp pallet |
| 4 | Bảng so sánh thời gian hai thuật toán |
| 5 | Thoát chương trình |

Nếu kết quả có hơn 30 chữ số, chương trình chỉ hiển thị số chữ số.

1.3. Các trường hợp đặc biệt

| Trường hợp                   | Kết quả xử lý |
|------------------------------|----------------------------------------|
| n = 1                        | 1 cách                                 |
| n = 2                        | 2 cách                                 |
| n = 0                        | Báo lỗi                                |
| n âm                         | Báo lỗi                                |
| Nhập số thực                 | Báo lỗi                                |
| Nhập chữ                     | Báo lỗi                                |
| n lớn hơn giới hạn chức năng | Báo lỗi đúng giới hạn                  |
| n = 8                        | Có 34 cách xếp                         |
| n = 1.000                    | Dùng vòng lặp, không bị RecursionError |
| Chọn menu ngoài 1–5          | Báo lựa chọn không hợp lệ              |

2. Công thức và thiết kế thuật toán

Một dãy kệ có thể được bắt đầu bằng:

- Pallet dài 1 mét: phần còn lại dài n - 1 mét.
- Pallet dài 2 mét: phần còn lại dài n - 2 mét.

Do đó:

- ways(1) = 1
- ways(2) = 2
- ways(n) = ways(n - 1) + ways(n - 2)

3. Phân tích các hàm

3.1. Hàm ways_naive(n)

Ý tưởng: Tính trực tiếp theo công thức truy hồi.

Trường hợp cơ sở:
- n = 1 trả về 1.
- n = 2 trả về 2.

Bước đệ quy:
- Gọi ways_naive(n - 1).
- Gọi ways_naive(n - 2).
- Cộng hai kết quả.

Điều kiện dừng: Khi n giảm về 1 hoặc 2.

Độ phức tạp:
- Thời gian: O(2^n), tăng rất nhanh.
- Bộ nhớ phụ: O(n) do ngăn xếp đệ quy.
3.2. Cây lời gọi ways_naive(5)

Cây lời gọi:

```text
ways_naive(5)
├── ways_naive(4)
│   ├── ways_naive(3)
│   │   ├── ways_naive(2)
│   │   └── ways_naive(1)
│   └── ways_naive(2)
└── ways_naive(3)
    ├── ways_naive(2)
    └── ways_naive(1)
```

Kết quả:

ways(5) = ways(4) + ways(3)

ways(4) = ways(3) + ways(2)

ways(3) = ways(2) + ways(1)

ways(5) = 3 + 2 = 5.

Tổng số lời gọi là 9.

Các lời gọi bị lặp:
- ways_naive(3) được gọi 2 lần.
- ways_naive(2) được gọi 3 lần.
- ways_naive(1) được gọi 2 lần.

Nguyên nhân: Mỗi nhánh lại tính lại những giá trị đã được tính ở nhánh khác. Đây là nguyên nhân khiến thuật toán chậm.

3.3. Hàm count_calls(n)

Mục đích: Đếm số lần gọi của thuật toán không nhớ nhưng không thực sự chạy ways_naive.

Công thức:

- count_calls(1) = 1.
- count_calls(2) = 1.
- count_calls(n) = 1 + count_calls(n - 1) + count_calls(n - 2).

Trường hợp cơ sở: n = 1 hoặc n = 2, trả về 1.

Bước đệ quy: Cộng 1 cho lời gọi hiện tại với số lời gọi của hai nhánh con.

Điều kiện dừng: Khi n giảm về 1 hoặc 2.

3.4. Bảng số lời gọi

| n  | Số lời gọi |
|---:|-----------:|
| 10 | 109        |
| 20 | 13.529     |
| 25 | 150.049    |
| 30 | 1.664.079  |

Khi n tăng thêm 1, số lời gọi tăng xấp xỉ 1,618 lần khi n đủ lớn.

Đây là tốc độ tăng theo tỷ lệ vàng, tương tự tốc độ tăng của dãy Fibonacci.

3.5. Hàm ways_cached(n)

Ý tưởng: Sử dụng functools.lru_cache để lưu kết quả đã tính.

Khi một giá trị n được tính lần đầu, kết quả được lưu vào cache. Nếu cần tính lại cùng giá trị đó, chương trình lấy kết quả đã lưu thay vì tính lại.

Trường hợp cơ sở:
- n = 1 trả về 1.
- n = 2 trả về 2.

Bước đệ quy:
- Tính ways_cached(n - 1).
- Tính ways_cached(n - 2).
- Lưu kết quả vào cache.

Mỗi giá trị n chỉ được tính thực sự một lần trong một lượt tính sạch cache.

Độ phức tạp:
- Thời gian: O(n) phép tính.
- Bộ nhớ phụ: O(n) cho cache và ngăn xếp đệ quy.

Vì sao nhanh hơn?

Ví dụ ways_cached(5), chương trình chỉ cần tính các giá trị 1, 2, 3, 4, 5 một lần. Những lần gọi trùng sẽ lấy kết quả từ cache.

Vì sao vẫn có thể gặp RecursionError?

Mặc dù không tính lại kết quả, ways_cached vẫn sử dụng đệ quy. Với n lớn, độ sâu ngăn xếp vẫn tăng theo n.

Khi n = 1.000, số tầng đệ quy có thể vượt giới hạn đệ quy mặc định của Python. Vì vậy lru_cache không giải quyết được vấn đề độ sâu đệ quy.

3.6. Hàm ways_loop(n)

Ý tưởng: Dùng vòng lặp để tính lần lượt từ n = 3 đến n cần tìm.

Khởi tạo:
- previous_two = 1.
- previous_one = 2.

Mỗi bước:
- current = previous_one + previous_two.
- Cập nhật hai biến lưu kết quả trước đó.

Độ phức tạp:
- Thời gian: O(n).
- Bộ nhớ phụ: O(1).

Ưu điểm: Không sử dụng đệ quy nên không gặp RecursionError khi n = 1.000.

3.7. Hàm ways(n)

Chọn thuật toán theo chiều dài:

- Nếu n từ 1 đến 400: dùng ways_cached.
- Nếu n từ 401 đến 1.000: dùng ways_loop.

Lý do:
- ways_cached nhanh với n vừa phải.
- ways_loop không bị giới hạn độ sâu đệ quy khi n lớn.

3.8. Hàm layouts(n)

Mỗi cách xếp được tạo bằng hai hướng:

1. Bắt đầu bằng pallet 1 mét, sau đó ghép các cách xếp của n - 1.
2. Bắt đầu bằng pallet 2 mét, sau đó ghép các cách xếp của n - 2.

Nhánh pallet 1 mét được duyệt trước nên kết quả được sắp theo yêu cầu.

Trường hợp cơ sở:
- n = 1: ["1"].
- n = 2: ["1 + 1", "2"].

Với n = 8, số cách xếp là 34.

Độ phức tạp:
- Thời gian: O(F(n) × n), với F(n) là số cách xếp.
- Bộ nhớ: O(F(n) × n) để lưu danh sách kết quả.

4. Đo thời gian thực thi

Chương trình đo hai hàm:
- ways_naive(n).
- ways_cached(n).

Các giá trị n:
- 20.
- 24.
- 28.

Trước mỗi lần đo ways_cached, chương trình gọi ways_cached.cache_clear() để xóa dữ liệu đã lưu.

Kết quả đo phụ thuộc vào máy tính, phiên bản Python và tình trạng hệ thống.

Bảng kết quả cần điền sau khi chạy chức năng 4 trên máy cá nhân:

| n | Không nhớ (ms) | lru_cache (ms) |
|---:|--------------:|---------------:|
| 20 | 1.309         | 0.052          |
| 24 | 11.343        | 0.052          |
| 28 | 87.790        | 0.059          |

Nhận xét:
- Bản không nhớ tăng thời gian rất nhanh khi n tăng.
- Bản lru_cache nhanh hơn đáng kể vì không tính lặp lại các giá trị.
- Bản lru_cache vẫn có giới hạn độ sâu đệ quy.

5. Luồng hoạt động chương trình

1. Hiển thị menu chính.
2. Người dùng chọn một chức năng.
3. Chương trình kiểm tra lựa chọn.
4. Nếu chọn chức năng 1:
   - Nhập n từ 1 đến 1.000.
   - n <= 400 dùng ways_cached.
   - n > 400 dùng ways_loop.
   - Nếu kết quả quá 30 chữ số, hiển thị số chữ số.
5. Nếu chọn chức năng 2:
   - Nhập n từ 1 đến 30.
   - Gọi count_calls và hiển thị số lời gọi.
6. Nếu chọn chức năng 3:
   - Nhập n từ 1 đến 8.
   - Gọi layouts và in từng cách xếp.
7. Nếu chọn chức năng 4:
   - Đo thời gian hai thuật toán.
   - Hiển thị bảng kết quả.
8. Nếu chọn chức năng 5:
   - Thoát chương trình.
9. Nếu nhập sai menu hoặc dữ liệu:
   - In thông báo lỗi.
   - Quay lại menu chính.
