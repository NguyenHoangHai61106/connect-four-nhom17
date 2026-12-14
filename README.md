# CONNECT FOUR AI – NHÓM 17

Dự án xây dựng trò chơi Connect Four (Cờ kết nối bốn) bằng ngôn ngữ Python, được thực hiện trong khuôn khổ học phần Trí tuệ nhân tạo tại Trường Đại học Công nghiệp Hà Nội.

Trò chơi tích hợp trí tuệ nhân tạo sử dụng thuật toán **Minimax kết hợp kỹ thuật cắt tỉa Alpha-Beta**, hàm đánh giá heuristic và giao diện đồ họa được xây dựng bằng Pygame.

## 1. Tính năng chính

- Chế độ chơi giữa người chơi và máy tính (AI).
- Bàn cờ Connect Four tiêu chuẩn gồm 6 hàng và 7 cột.
- AI lựa chọn nước đi bằng thuật toán Minimax.
- Tích hợp kỹ thuật cắt tỉa Alpha-Beta nhằm giảm số nhánh tìm kiếm không cần thiết.
- Hàm đánh giá trạng thái bàn cờ dựa trên 69 cửa sổ gồm bốn ô liên tiếp.
- Hỗ trợ ba mức độ khó: Easy, Medium và Hard.
- Chức năng tạo ván đấu mới (New Match).
- Kiểm tra và thông báo kết quả thắng, thua hoặc hòa.
- So sánh hiệu năng giữa Minimax thuần túy và Minimax kết hợp Alpha-Beta.
- Có các chương trình kiểm thử bàn cờ và thuật toán AI.

## 2. Hình ảnh chương trình

### Giao diện trò chơi

![Giao diện trò chơi](screenshots/main-gameplay.png)

### Các nút điều khiển và bảng điểm

![Các nút điều khiển và bảng điểm](screenshots/controls-and-scoreboard.png)

### Trạng thái người chơi chiến thắng

![Người chơi chiến thắng](screenshots/user-win-state.png)

### Trạng thái AI chiến thắng

![AI chiến thắng](screenshots/ai-win-state.png)

## 3. Công nghệ sử dụng

| Công nghệ | Mục đích |
|---|---|
| Python 3.14.11 | Ngôn ngữ lập trình chính |
| Pygame CE 2.5.8 | Xây dựng giao diện đồ họa |
| NumPy 2.5.5 | Biểu diễn và xử lý bàn cờ |
| Matplotlib 3.11.2 | Vẽ biểu đồ kết quả thực nghiệm |
| Minimax | Thuật toán tìm kiếm đối kháng |
| Alpha-Beta | Kỹ thuật cắt tỉa nhánh tìm kiếm |

## 4. Cấu trúc dự án

```text
connect-four/
├── main.py
├── config.py
├── board.py
├── ai.py
├── ui.py
├── benchmark.py
├── plot_results.py
├── test_board.py
├── test_ai.py
├── test_ai_random.py
├── connect_four.py
├── requirements.txt
├── run_game.bat
├── README.md
├── LICENSE
├── .gitignore
├── screenshots/
└── results/
    ├── benchmark_repeated.csv
    ├── Hinh_4_1_So_nut_duyet.png
    └── Hinh_4_2_Thoi_gian_xu_ly.png
```

**Lưu ý:** `main.py` là tệp khởi chạy phiên bản chương trình được tổ chức theo các module. Tệp `connect_four.py` được giữ lại để lưu phiên bản mã nguồn dạng một tệp ban đầu.

## 5. Cài đặt và khởi chạy

### Yêu cầu hệ thống

- Hệ điều hành Windows.
- Python 3.14.11 hoặc phiên bản Python 3 tương thích với các thư viện trong dự án.

### Cách 1: Khởi chạy nhanh

Sau khi tải hoặc giải nén dự án, mở thư mục `connect-four` và nhấn đúp vào tệp:

```text
run_game.bat
```

Chương trình sẽ tự động kiểm tra Python, tạo môi trường ảo `.venv` nếu chưa có, cài đặt các thư viện cần thiết và khởi chạy trò chơi.

### Cách 2: Khởi chạy bằng Terminal

**Bước 1: Tải mã nguồn về máy**

```bash
git clone https://github.com/NguyenHoangHai61106/connect-four-nhom17.git
```

**Bước 2: Truy cập thư mục dự án**

```bash
cd connect-four-nhom17
```

**Bước 3: Tạo môi trường ảo**

```bash
python -m venv .venv
```

**Bước 4: Kích hoạt môi trường ảo**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Bước 5: Cài đặt thư viện**

```bash
python -m pip install -r requirements.txt
```

**Bước 6: Khởi chạy trò chơi**

```bash
python main.py
```

## 6. Hướng dẫn chơi

1. Khởi chạy chương trình bằng `main.py` hoặc `run_game.bat`.
2. Nhấn chuột vào một cột trên bàn cờ để thả quân.
3. Mục tiêu là tạo được bốn quân liên tiếp theo chiều ngang, chiều dọc hoặc đường chéo.
4. Sau lượt của người chơi, AI sẽ tự động phân tích và thực hiện nước đi.
5. Lựa chọn độ khó Easy, Medium hoặc Hard.
6. Sử dụng nút New Match để bắt đầu ván đấu mới.

## 7. Điều khiển

| Thao tác | Chức năng |
|---|---|
| Nhấn chuột vào cột | Thả quân cờ |
| Phím N | Bắt đầu ván mới |
| Phím 1 | Chọn độ khó Easy |
| Phím 2 | Chọn độ khó Medium |
| Phím 3 | Chọn độ khó Hard |

## 8. Nguyên lý hoạt động của AI

AI sử dụng hai phiên bản thuật toán để xây dựng và so sánh:

- **Minimax:** Phân tích các trạng thái có thể xảy ra trong tương lai, lựa chọn nước đi dựa trên chiến lược MAX–MIN.
- **Alpha-Beta:** Kết hợp với Minimax để loại bỏ những nhánh tìm kiếm không cần thiết mà không làm thay đổi kết quả đánh giá trong cùng điều kiện tìm kiếm.
- **Hàm đánh giá heuristic:** Đánh giá thế cờ dựa trên các cửa sổ gồm bốn ô liên tiếp, cơ hội tạo chuỗi thắng, nguy cơ từ đối thủ và lợi thế của cột giữa.

### Các mức độ khó

| Mức độ | Độ sâu tìm kiếm |
|---|---:|
| Easy | 3 |
| Medium | 4 |
| Hard | 5 |

Mức Hard được thiết lập làm mặc định.

## 9. Kiểm thử chương trình

Có thể chạy các chương trình kiểm thử bằng những lệnh sau:

```bash
python test_board.py
python test_ai.py
python test_ai_random.py
```

Các chương trình kiểm thử được sử dụng để kiểm tra luật chơi, khả năng tìm nước thắng, chặn đối thủ và hoạt động của AI.

## 10. Đánh giá hiệu năng

Dự án thực hiện so sánh Minimax thuần túy với Minimax kết hợp Alpha-Beta ở các mức độ sâu từ 1 đến 6.

Các chỉ số được sử dụng để đánh giá gồm:

- Số lượng nút tìm kiếm.
- Thời gian xử lý.
- Tính nhất quán của kết quả đánh giá giữa hai thuật toán.

Mỗi mức độ sâu được thực hiện ba lần và sử dụng giá trị trung vị để so sánh.

**Chạy chương trình benchmark:**

```bash
python benchmark.py
```

**Tạo biểu đồ kết quả:**

```bash
python plot_results.py
```

Dữ liệu thực nghiệm và các biểu đồ được lưu trong thư mục `results/`.

## 11. Thông tin dự án và ghi nhận nguồn tham khảo

Dự án được thực hiện bởi **Nhóm 17** trong khuôn khổ học phần Trí tuệ nhân tạo tại Trường Đại học Công nghiệp Hà Nội.

Trong quá trình phát triển, nhóm sử dụng dự án mã nguồn mở ban đầu làm tài liệu tham khảo:

- M. Mansoor Ur Rehman – [connect-four-ai-minimax](https://github.com/imnxr/connect-four-ai-minimax).

Nhóm đã tổ chức lại mã nguồn thành các module riêng biệt, đồng thời phát triển và bổ sung các nội dung như biểu diễn bàn cờ bằng NumPy, kiểm thử và thực nghiệm so sánh hiệu năng thuật toán.

Các thông báo bản quyền và điều khoản giấy phép của mã nguồn tham khảo được giữ theo tệp `LICENSE`.

## 12. Giấy phép

Thông tin về giấy phép sử dụng và phân phối dự án được trình bày trong tệp `LICENSE` đi kèm mã nguồn.