# PHÂN TÍCH GDP VÀ LẠM PHÁT VIỆT NAM
# PHÂN TÍCH CÁC CHỈ SỐ THỐNG KÊ

import pandas as pd
import numpy as np

# 1. Đọc dữ liệu đã xử lý
du_lieu = pd.read_csv("vietnam_economic_data.csv")

# 2. Tính toán thống kê GDP
gdp_trung_binh = du_lieu["Tang_truong_%"].mean()
gdp_cao_nhat = du_lieu["Tang_truong_%"].max()
gdp_thap_nhat = du_lieu["Tang_truong_%"].min()
gdp_do_lech_chuan = du_lieu["Tang_truong_%"].std()

# 3. Tính toán thống kê lạm phát
lam_phat_trung_binh = du_lieu["Lam_phat_%"].mean()
lam_phat_cao_nhat = du_lieu["Lam_phat_%"].max()
lam_phat_thap_nhat = du_lieu["Lam_phat_%"].min()
lam_phat_do_lech_chuan = du_lieu["Lam_phat_%"].std()

# 4. Xác định năm có GDP cao nhất và thấp nhất
nam_gdp_cao_nhat = du_lieu.loc[
    du_lieu["Tang_truong_%"].idxmax(), "Nam"
]

nam_gdp_thap_nhat = du_lieu.loc[
    du_lieu["Tang_truong_%"].idxmin(), "Nam"
]

# 5. Xác định năm có lạm phát cao nhất và thấp nhất
nam_lam_phat_cao_nhat = du_lieu.loc[
    du_lieu["Lam_phat_%"].idxmax(), "Nam"
]

nam_lam_phat_thap_nhat = du_lieu.loc[
    du_lieu["Lam_phat_%"].idxmin(), "Nam"
]

# 6. Hiển thị kết quả thống kê
print("\n========== THỐNG KÊ TĂNG TRƯỞNG GDP ==========")

print(f"GDP trung bình: {gdp_trung_binh:.2f}%")
print(f"GDP cao nhất: {gdp_cao_nhat:.2f}% - Năm {nam_gdp_cao_nhat}")
print(f"GDP thấp nhất: {gdp_thap_nhat:.2f}% - Năm {nam_gdp_thap_nhat}")
print(f"Độ lệch chuẩn GDP: {gdp_do_lech_chuan:.2f}")

print("\n========== THỐNG KÊ LẠM PHÁT ==========")

print(f"Lạm phát trung bình: {lam_phat_trung_binh:.2f}%")
print(f"Lạm phát cao nhất: {lam_phat_cao_nhat:.2f}% - Năm {nam_lam_phat_cao_nhat}")
print(f"Lạm phát thấp nhất: {lam_phat_thap_nhat:.2f}% - Năm {nam_lam_phat_thap_nhat}")
print(f"Độ lệch chuẩn lạm phát: {lam_phat_do_lech_chuan:.2f}")

# 7. Tính hệ số tương quan giữa GDP và lạm phát
he_so_tuong_quan = np.corrcoef(
    du_lieu["Tang_truong_%"],
    du_lieu["Lam_phat_%"]
)[0, 1]

print("\n========== PHÂN TÍCH TƯƠNG QUAN ==========")
print(f"Hệ số tương quan GDP và lạm phát: {he_so_tuong_quan:.3f}")
