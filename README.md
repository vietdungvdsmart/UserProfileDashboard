# UserProfileDashboard

Bảng điều khiển phân tích hồ sơ người dùng cho Yoga App.

## Mô Tả

Ứng dụng Streamlit để phân tích dữ liệu hồ sơ người dùng từ file Excel. Dashboard này cung cấp các biểu đồ và thống kê về:
- Phân bố độ tuổi và giới tính
- Chiều cao và cân nặng
- Trình độ tập luyện
- Mong muốn chữa bệnh
- Nhu cầu sức khỏe
- Chống chỉ định

## Yêu Cầu

- Python 3.11+
- pip

## Cài Đặt

1. Tạo môi trường ảo (nếu chưa có):
```bash
python3 -m venv .venv
source .venv/bin/activate  # Trên Windows: .venv\Scripts\activate
```

2. Cài đặt dependencies:
```bash
pip install -r requirements.txt
```

## Chạy Ứng Dụng

```bash
streamlit run app.py
```

Ứng dụng sẽ mở tại `http://localhost:8501`

## Sử Dụng

1. Nhập đường dẫn file Excel trong ô "Đường dẫn file Excel"
2. Nhấn nút "Tải Dữ Liệu" để tải dữ liệu
3. Chọn bộ lọc ngôn ngữ trong sidebar (Tiếng Việt / Tiếng Anh / Cả Hai)
4. Lọc theo độ tuổi và giới tính nếu cần
5. Xem các biểu đồ và thống kê

## Tính Năng

- **Lọc theo ngôn ngữ**: Chọn hiển thị dữ liệu tiếng Việt, tiếng Anh, hoặc cả hai
- **Chuẩn hóa giá trị**: Tự động chuyển đổi giá trị tiếng Anh sang tiếng Việt khi chọn "Cả Hai"
- **Xử lý đa giá trị**: Tự động tách các giá trị được phân cách bởi newline trong các trường đa giá trị
- **Nhóm theo chiều kích**: Biểu đồ được nhóm theo độ tuổi và giới tính
- **Xuất dữ liệu**: Xuất dữ liệu đã lọc ra file CSV

## Cấu Trúc File

```
UserProfileDashboard/
├── app.py                    # Ứng dụng Streamlit chính
├── utils/
│   ├── __init__.py
│   ├── data_loader.py        # Tải và xử lý file Excel
│   ├── data_processor.py     # Xử lý, lọc, chuẩn hóa dữ liệu
│   ├── charts.py             # Tạo biểu đồ
│   └── translations.py       # Bản dịch tiếng Việt
├── styles/
│   └── custom.css            # CSS tùy chỉnh
├── requirements.txt          # Dependencies
└── README.md                 # Tài liệu này
```

## Dữ Liệu Đầu Vào

File Excel phải có các cột sau:
- Ngày khảo sát
- Độ tuổi
- Giới tính
- Chiều cao
- Cân nặng
- Trình độ tập
- Mong muốn chữa bệnh
- Nhu cầu sức khỏe
- Chống chỉ định

Lưu ý: Các bản ghi không có "Ngày khảo sát" sẽ bị loại bỏ.

## Phát Triển

Để phát triển thêm:
1. Chỉnh sửa các file trong `utils/` để thêm tính năng xử lý dữ liệu
2. Thêm biểu đồ mới trong `utils/charts.py`
3. Cập nhật bản dịch trong `utils/translations.py`
