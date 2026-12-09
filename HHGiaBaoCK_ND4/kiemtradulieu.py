# PHÂN TÍCH GDP VÀ LẠM PHÁT VIỆT NAM

import pandas as pd

# 1. Đọc dữ liệu GDP
du_lieu_gdp = pd.read_csv("vietnam_gdp_growth_1985_2024.csv")

# 2. Đọc dữ liệu lạm phát
du_lieu_lam_phat = pd.read_csv("vietnam_inflation_1996_2024.csv")

# 3. Kết hợp hai bộ dữ liệu theo năm
du_lieu = pd.merge(
    du_lieu_gdp,
    du_lieu_lam_phat,
    on="Nam",
    how="inner"
)

# 4. Sắp xếp dữ liệu theo thứ tự năm tăng dần
du_lieu = du_lieu.sort_values(
    by="Nam"
).reset_index(drop=True)

# 5. Hiển thị thông tin tổng quan về dữ liệu
print("\n========== THÔNG TIN DỮ LIỆU ==========")
du_lieu.info()

# 6. Hiển thị 5 dòng dữ liệu đầu tiên
print("\n========== 5 DÒNG DỮ LIỆU ĐẦU TIÊN ==========")
print(du_lieu.head())

# 7. Thống kê mô tả dữ liệu
print("\n========== THỐNG KÊ MÔ TẢ ==========")
print(du_lieu.describe())

# 8. Kiểm tra các giá trị bị thiếu
print("\n========== KIỂM TRA GIÁ TRỊ THIẾU ==========")
print(du_lieu.isnull().sum())

# 9. Kiểm tra các dòng dữ liệu trùng lặp
print("\n========== KIỂM TRA DỮ LIỆU TRÙNG LẶP ==========")
print("Số dòng trùng lặp:", du_lieu.duplicated().sum())

# 10. Lưu bộ dữ liệu sau khi kết hợp
du_lieu.to_csv(
    "vietnam_economic_data.csv",
    index=False
)

# 11. Thông báo kết quả
print("\n========== KẾT QUẢ XỬ LÝ ==========")
print("Đã kết hợp thành công hai bộ dữ liệu.")
print("Số năm dữ liệu:", len(du_lieu))
print("Năm bắt đầu:", du_lieu["Nam"].min())
print("Năm kết thúc:", du_lieu["Nam"].max())
print("Đã lưu dữ liệu vào vietnam_economic_data.csv")
