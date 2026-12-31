# Phân tích và thiết kế: bảng test cho hàm lọc hàng sắp hết

## 1. Input / Output

| Hàm              | Đầu vào (kiểu dữ liệu)                                                                                                                                                | Trả về khi hợp lệ                                                                                         | Trả về trong các bẫy                                                                                                                                                                                                                                                                        |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `groups_of`      | Một `case` dạng tuple `((stock, threshold), expected)`; `stock` là list các tuple `(mã hàng: str, số tồn: int)`, `threshold` là số nguyên; `expected` là list mã hàng | List tên các nhóm biên mà dòng test thuộc về, theo đúng thứ tự trong `GROUPS`                             | `stock` rỗng thuộc nhóm `rỗng`; có một dòng thuộc `một phần tử`; hai dòng có cùng số tồn thuộc `có trùng`; mã tăng hoặc giảm dần thuộc `đã xếp hoặc đảo ngược`; `stock` không rỗng nhưng `expected` rỗng thuộc `không tồn tại`. Một dòng có thể thuộc nhiều nhóm hoặc không thuộc nhóm nào. |
| `missing_groups` | `cases`: list các dòng test cùng cấu trúc trên                                                                                                                        | List tên các nhóm chưa xuất hiện trong bất kỳ dòng nào, theo thứ tự `GROUPS`                              | Bảng rỗng trả về cả năm nhóm; bảng đã phủ đủ năm nhóm trả về `[]`.                                                                                                                                                                                                                          |
| `first_kill`     | `cases`: list dòng test; `func`: hàm nhận `(stock, threshold)`                                                                                                        | Số thứ tự từ 1 của dòng đầu tiên mà hàm trả khác `expected` hoặc báo lỗi; trả `None` nếu mọi dòng đều đạt | Bắt cả ngoại lệ như `ValueError`; truyền bản sao của `stock` để hàm thử có sửa/xóa dữ liệu cũng không làm thay đổi bảng gốc.                                                                                                                                                                |
| `table_report`   | `cases`, hàm đúng `reference`, list các hàm lỗi `buggy`                                                                                                               | List các dòng báo cáo gồm số dòng và trạng thái hàm đúng, nhóm còn thiếu, kết quả từng bản lỗi            | Nếu `reference` sai thì ghi `sai ở dòng k`; nếu không thiếu nhóm ghi `không`; bản lỗi không bị bắt ghi `LỌT`; nếu bị phát hiện ghi `bị bắt ở dòng k`.                                                                                                                                       |

## 2. Bốn bản lỗi

| Bản lỗi | Dòng lệnh sai                                                                      | Nhóm biên                | Dữ liệu nhỏ nhất làm lộ lỗi                     | Kết quả sai / kết quả đúng                                                                       |
| ------- | ---------------------------------------------------------------------------------- | ------------------------ | ----------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| 1       | Điều kiện dùng `quantity <= threshold` thay vì `quantity < threshold`              | Giá trị đúng bằng ngưỡng | `stock = [("A", 5)]`, `threshold = 5`           | Sai: `["A"]`; đúng: `[]`. Hàng có số tồn bằng ngưỡng không thuộc diện sắp hết.                   |
| 2       | Trả list theo thứ tự duyệt mà không dùng `sorted(...)`                             | Mã đã xếp hoặc đảo ngược | `stock = [("B", 1), ("A", 1)]`, `threshold = 2` | Sai: `["B", "A"]`; đúng: `["A", "B"]`. Hàm phải sắp mã tăng dần, không phụ thuộc thứ tự nhập.    |
| 3       | Xử lý riêng `stock` rỗng bằng cách phát sinh `ValueError` thay vì trả kết quả rỗng | Rỗng                     | `stock = []`, `threshold = 5`                   | Sai: báo `ValueError`; đúng: `[]`. Danh sách không có mặt hàng thì không có mã nào dưới ngưỡng.  |
| 4       | Điều kiện dùng `0 < quantity < threshold`, loại bỏ nhầm số tồn bằng 0              | Hàng tồn 0               | `stock = [("A", 0)]`, `threshold = 1`           | Sai: `[]`; đúng: `["A"]`. Hàng đã hết hoàn toàn vẫn phải xuất hiện trong danh sách hàng sắp hết. |

**Giải thích dữ liệu làm lộ lỗi:** Bản lỗi 1 cần ít nhất một mặt hàng có tồn đúng bằng ngưỡng. Bản lỗi 2 cần ít nhất hai mã được chọn nhưng thứ tự đầu vào giảm dần để thấy khác biệt. Bản lỗi 3 chỉ cần list rỗng. Bản lỗi 4 chỉ cần một mặt hàng có tồn bằng 0 và ngưỡng lớn hơn 0.

## 3. Thiết kế bảng CASES

| Dòng | stock, threshold                                            | Kết quả mong đợi (tính tay) | Nhóm biên                            | Bắt bản lỗi                                                                      |
| ---: | ----------------------------------------------------------- | --------------------------- | ------------------------------------ | -------------------------------------------------------------------------------- |
|    1 | `[]`, `5`                                                   | `[]`                        | rỗng                                 | Bản lỗi 3: phát sinh `ValueError` thay vì trả list rỗng.                         |
|    2 | `[("SP01", 2)]`, `5`                                        | `["SP01"]`                  | một phần tử                          | Kiểm tra trường hợp chỉ có một mặt hàng; xác nhận mã dưới ngưỡng được lấy.       |
|    3 | `[("SP01", 2), ("SP02", 5), ("SP03", 8)]`, `5`              | `["SP01"]`                  | đã xếp hoặc đảo ngược                | Bản lỗi 1: đưa nhầm `SP02` có số tồn bằng ngưỡng vào kết quả.                    |
|    4 | `[("SP04", 0), ("SP03", 2), ("SP02", 2), ("SP01", 8)]`, `5` | `["SP02", "SP03", "SP04"]`  | có trùng; đã xếp hoặc đảo ngược      | Bản lỗi 2: trả mã theo thứ tự nhập thay vì tăng dần; bản lỗi 4: bỏ `SP04` tồn 0. |
|    5 | `[("SP01", 6), ("SP02", 8)]`, `5`                           | `[]`                        | đã xếp hoặc đảo ngược; không tồn tại | Kiểm tra trường hợp stock có dữ liệu nhưng không mã nào dưới ngưỡng.             |

Bảng có đúng 5 dòng, phủ đủ năm nhóm biên. Dòng 4 đồng thời có số tồn trùng, mã theo thứ tự giảm dần và mặt hàng tồn 0. Dòng 3 có một mặt hàng bằng ngưỡng để bắt lỗi nhầm `<` thành `<=`. Vì vậy bảng không chỉ đủ nhóm mà còn có dữ liệu đặc thù để bắt cả bốn bản lỗi.

Kết quả tính tay của từng dòng:

- Dòng 1: không có mặt hàng nên kết quả là `[]`.
- Dòng 2: `SP01` có tồn 2 nhỏ hơn 5 nên kết quả là `["SP01"]`.
- Dòng 3: chỉ `SP01` có tồn nhỏ hơn 5; `SP02` bằng 5 và `SP03` lớn hơn 5 nên kết quả là `["SP01"]`.
- Dòng 4: `SP04` có tồn 0, `SP03` và `SP02` có tồn 2; cả ba đều nhỏ hơn 5. Sắp theo mã tăng dần được `["SP02", "SP03", "SP04"]`.
- Dòng 5: tồn 6 và 8 đều không nhỏ hơn 5 nên kết quả là `[]`.

## 4. Giải thuật first_kill và lưu đồ

**B1.** Khởi tạo vòng lặp duyệt `cases` theo thứ tự, đánh số từ 1 bằng `enumerate(cases, start=1)`.

**B2.** Với mỗi dòng, tách `args` và `expected`; lấy `stock` từ `args[0]` và tạo `stock_copy = list(args[0])`. Tạo bộ tham số mới gồm bản sao stock và các tham số còn lại.

**B3.** Gọi `func` với bộ tham số mới bên trong `try`.

**B4.** Nếu hàm báo bất kỳ ngoại lệ nào, xem dòng hiện tại là dòng đầu tiên bắt được lỗi và trả về số thứ tự của dòng đó. Không để ngoại lệ làm dừng công cụ đánh giá các hàm khác.

**B5.** Nếu hàm chạy bình thường nhưng kết quả khác `expected`, trả về số thứ tự dòng hiện tại.

**B6.** Nếu kết quả bằng mong đợi, chuyển sang dòng tiếp theo. Nếu duyệt hết bảng mà không có dòng lỗi, trả về `None`.

Lưu đồ:

```text
Bắt đầu
   |
   v
Duyệt dòng test, đánh số từ 1
   |
   v
Còn dòng test? -------- Không --------> Trả None
   |
  Có
   |
   v
Sao chép stock, gọi func(*args)
   |
   v
Hàm báo lỗi? -------- Có ------------> Trả số dòng hiện tại
   |
  Không
   |
   v
Kết quả khác expected? -- Có --------> Trả số dòng hiện tại
   |
  Không
   |
   v
Chuyển sang dòng tiếp theo
   |
   +-------------------------------> quay lại kiểm tra dòng
```

Việc sao chép `stock` rất quan trọng: nếu hàm thử gọi `stock.clear()`, `stock.sort()` hoặc sửa phần tử, dữ liệu trong `CASES` vẫn giữ nguyên để các bản lỗi tiếp theo được kiểm tra trên cùng dữ liệu ban đầu. Mỗi hàm được đánh giá độc lập từ dòng đầu tiên.
