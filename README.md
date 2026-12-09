# Dự án Python nâng cao

Ứng dụng Streamlit tổng hợp 4 nội dung:
1. Mô phỏng chuyển động Brown.
2. Dashboard phân tích giá cổ phiếu.
3. Phân tích và dự đoán Cholesterol bằng hồi quy tuyến tính.
4. Phân tích GDP và lạm phát Việt Nam.

## Chạy cục bộ
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Triển khai trên Render
Build Command: `pip install -r requirements.txt`

Start Command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT`
