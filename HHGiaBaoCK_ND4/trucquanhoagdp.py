# PHÂN TÍCH GDP VÀ LẠM PHÁT VIỆT NAM
# TRỰC QUAN HÓA DỮ LIỆU BẰNG MATPLOTLIB VÀ SEABORN

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Thiết lập giao diện biểu đồ
plt.rcParams["font.family"] = "Arial"
plt.rcParams["axes.unicode_minus"] = False

sns.set_theme(style="whitegrid")

# Đọc dữ liệu
du_lieu_gdp = pd.read_csv("vietnam_gdp_growth_1985_2024.csv")
du_lieu_lam_phat = pd.read_csv("vietnam_inflation_1996_2024.csv")

# Kết hợp dữ liệu theo năm
du_lieu = pd.merge(
    du_lieu_gdp,
    du_lieu_lam_phat,
    on="Nam",
    how="inner"
)

du_lieu = du_lieu.sort_values("Nam")

# Tạo thư mục lưu biểu đồ
os.makedirs("bieudo", exist_ok=True)


# BIỂU ĐỒ 1: TỐC ĐỘ TĂNG TRƯỞNG GDP

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=du_lieu_gdp,
    x="Nam",
    y="Tang_truong_%",
    marker="o",
    color="#17365D",
    linewidth=2
)

plt.title(
    "TỐC ĐỘ TĂNG TRƯỞNG GDP VIỆT NAM (1985–2024)",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Năm", fontsize=12)
plt.ylabel("Tăng trưởng GDP (%)", fontsize=12)

plt.xticks(range(1985, 2025, 3), rotation=45)
plt.tight_layout()

plt.savefig("bieudo/bieu_do_1_gdp.png", dpi=300)
plt.show()

# BIỂU ĐỒ 2: TỶ LỆ LẠM PHÁT

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=du_lieu_lam_phat,
    x="Nam",
    y="Lam_phat_%",
    marker="o",
    color="#E67E22",
    linewidth=2
)

plt.title(
    "TỶ LỆ LẠM PHÁT VIỆT NAM (1996–2024)",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Năm", fontsize=12)
plt.ylabel("Lạm phát (%)", fontsize=12)

plt.xticks(range(1996, 2025, 2), rotation=45)
plt.tight_layout()

plt.savefig("bieudo/bieu_do_2_lam_phat.png", dpi=300)
plt.show()

# BIỂU ĐỒ 3: SO SÁNH GDP VÀ LẠM PHÁT

plt.figure(figsize=(12, 6))

plt.plot(
    du_lieu["Nam"],
    du_lieu["Tang_truong_%"],
    marker="o",
    linewidth=2,
    color="#17365D",
    label="Tăng trưởng GDP"
)

plt.plot(
    du_lieu["Nam"],
    du_lieu["Lam_phat_%"],
    marker="s",
    linewidth=2,
    color="#E67E22",
    label="Lạm phát"
)

plt.title(
    "SO SÁNH TĂNG TRƯỞNG GDP VÀ LẠM PHÁT (1996–2024)",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Năm", fontsize=12)
plt.ylabel("Tỷ lệ (%)", fontsize=12)

plt.xticks(range(1996, 2025, 2), rotation=45)
plt.legend()
plt.tight_layout()

plt.savefig("bieudo/bieu_do_3_so_sanh.png", dpi=300)
plt.show()

# BIỂU ĐỒ 4: MỐI TƯƠNG QUAN GIỮA GDP VÀ LẠM PHÁT

plt.figure(figsize=(9, 6))

sns.regplot(
    data=du_lieu,
    x="Tang_truong_%",
    y="Lam_phat_%",
    scatter_kws={"color": "#2874A6", "s": 65},
    line_kws={"color": "#E74C3C", "linewidth": 2}
)

plt.title(
    "MỐI TƯƠNG QUAN GIỮA GDP VÀ LẠM PHÁT",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Tăng trưởng GDP (%)", fontsize=12)
plt.ylabel("Lạm phát (%)", fontsize=12)

plt.tight_layout()

plt.savefig("bieudo/bieu_do_4_tuong_quan.png", dpi=300)
plt.show()


# THÔNG BÁO HOÀN THÀNH

print("\n==========================================")
print("ĐÃ HOÀN THÀNH TRỰC QUAN HÓA DỮ LIỆU!")
print("Số biểu đồ đã tạo: 4")
print("Thư mục lưu biểu đồ: bieudo/")
print("==========================================")