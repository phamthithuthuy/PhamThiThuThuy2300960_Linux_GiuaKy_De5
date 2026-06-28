<div align="center">

# Bài tập Linux giữa kỳ

**Lời giải Đề số 5**

| Họ và tên | Mã sinh viên |
| --- | --- |
| Phạm Thị Thu Thùy | 2300960 |

</div>

## Cấu trúc thư mục

```text
.
├── De_5/                 # Dữ liệu, kết quả CSV và chương trình của Đề số 5
├── assets/               # Ảnh sơ đồ và ảnh chụp mã nguồn
├── diagrams/             # Tệp nguồn sơ đồ
├── tests/run_tests.sh    # Kiểm thử tự động
└── README.md
```

## Nội dung bài làm

### Câu 1: Trích xuất tên sách và số trang

File `De_5/books.csv` gồm tên sách, tác giả, năm xuất bản, nhà xuất bản và số trang.

Lệnh lấy tên sách và số trang lưu vào `pages.csv`:

```bash
cd De_5
cut -d',' -f1,5 books.csv > pages.csv
```

Lệnh lấy 4 dòng cuối của file:

```bash
tail -n 4 books.csv
```

Bốn dòng cuối của `books.csv`:

```text
Lap trinh Python,Tran Thi Binh,2023,Giao duc,450
Mang may tinh,Le Minh Tuan,2021,Thong tin,380
He dieu hanh,Tran Van Minh,2018,Giao duc,500
Co so du lieu,Pham Hoang Long,2024,Thong tin,420
```

### Câu 2: Nối file và sắp xếp thư viện

File `books2.csv` được tạo thêm cùng cấu trúc với `books.csv`.

Lệnh nối hai file và chỉ giữ một dòng tiêu đề:

```bash
{ head -n 1 books.csv; tail -n +2 books.csv; tail -n +2 books2.csv; } > library.csv
```

Lệnh sắp xếp theo năm xuất bản ở cột 3:

```bash
{ head -n 1 library.csv; tail -n +2 library.csv | sort -t',' -k3,3n; } > library_sorted.csv
```

### Câu 3: Tính tổng các chữ số

Chương trình `sum_digits.py` nhập một số nguyên dương và tính tổng các chữ số.

```bash
python3 sum_digits.py
```

![Ảnh chụp mã nguồn sum_digits.py](assets/code-sum-digits.png)

![Sơ đồ xử lý sum_digits.py](assets/sum-digits.png)

### Câu 4: Kiểm tra user

Script `user_check.sh` nhập tên user, kiểm tra bằng lệnh `id` và in kết quả.

```bash
chmod +x user_check.sh
./user_check.sh
```

![Ảnh chụp mã nguồn user_check.sh](assets/code-user-check.png)

![Sơ đồ xử lý user_check.sh](assets/user-check.png)

### Câu 5: In bảng lũy thừa

Script `for_loop_example.sh` in bảng lũy thừa `2^n` với `n` từ 0 đến 10.

```bash
chmod +x for_loop_example.sh
./for_loop_example.sh
```

![Ảnh chụp mã nguồn for_loop_example.sh](assets/code-for-loop-example.png)

![Sơ đồ xử lý for_loop_example.sh](assets/for-loop-example.png)

## Kiểm thử

Chạy kiểm thử từ thư mục gốc:

```bash
bash tests/run_tests.sh
```

Bộ kiểm thử kiểm tra cú pháp Python, cú pháp Bash, nội dung các file CSV kết quả và một số trường hợp nhập liệu đại diện.

## Yêu cầu môi trường

- Linux và Bash.
- Python 3.
- Các lệnh `cut`, `tail`, `sort` và `id`.
