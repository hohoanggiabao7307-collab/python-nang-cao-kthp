# DASHBOARD PHÂN TÍCH GDP VÀ LẠM PHÁT VIỆT NAM
# XÂY DỰNG BẰNG STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# CẤU HÌNH TRANG
# THIẾT LẬP GIAO DIỆN
st.markdown("""
<style>
    .main {
        background-color: #F5F7FA;
    }

    h1, h2, h3 {
        color: #17365D;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 10px;
        border: 1px solid #DCE3EA;
    }

    section[data-testid="stSidebar"] {
        background-color: #17365D;
    }

    section[data-testid="stSidebar"] * {
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ĐỌC DỮ LIỆU
@st.cache_data
def doc_du_lieu():
    gdp = pd.read_csv("vietnam_gdp_growth_1985_2024.csv")
    lam_phat = pd.read_csv("vietnam_inflation_1996_2024.csv")

    du_lieu = pd.merge(
        gdp,
        lam_phat,
        on="Nam",
        how="inner"
    )

    return gdp, lam_phat, du_lieu


gdp, lam_phat, du_lieu = doc_du_lieu()

# TIÊU ĐỀ
st.title("📊 PHÂN TÍCH GDP VÀ LẠM PHÁT VIỆT NAM")

st.markdown("""
Dashboard phân tích tốc độ tăng trưởng GDP và tỷ lệ lạm phát
của Việt Nam thông qua dữ liệu kinh tế giai đoạn 1985–2024.
""")

st.divider()

# BỘ ĐIỀU KHIỂN
st.sidebar.title("⚙️ BỘ ĐIỀU KHIỂN")

st.sidebar.subheader("Khoảng thời gian")

nam_bat_dau, nam_ket_thuc = st.sidebar.slider(
    "Lựa chọn giai đoạn phân tích",
    min_value=1996,
    max_value=2024,
    value=(1996, 2024),
    step=1
)

# Lọc dữ liệu theo khoảng thời gian
gdp_loc = gdp[
    (gdp["Nam"] >= nam_bat_dau) &
    (gdp["Nam"] <= nam_ket_thuc)
]

lam_phat_loc = lam_phat[
    (lam_phat["Nam"] >= nam_bat_dau) &
    (lam_phat["Nam"] <= nam_ket_thuc)
]

du_lieu_loc = du_lieu[
    (du_lieu["Nam"] >= nam_bat_dau) &
    (du_lieu["Nam"] <= nam_ket_thuc)
]

st.sidebar.info(
    f"Giai đoạn đang xem: {nam_bat_dau} – {nam_ket_thuc}"
)

# CÁC CHỈ SỐ KPI
st.subheader("📌 TỔNG QUAN KINH TẾ")

cot1, cot2, cot3, cot4 = st.columns(4)

if not gdp_loc.empty:
    gdp_tb = gdp_loc["Tang_truong_%"].mean()
    gdp_max = gdp_loc["Tang_truong_%"].max()
else:
    gdp_tb = gdp_max = None

if not lam_phat_loc.empty:
    lp_tb = lam_phat_loc["Lam_phat_%"].mean()
    lp_max = lam_phat_loc["Lam_phat_%"].max()
else:
    lp_tb = lp_max = None

cot1.metric(
    "GDP trung bình",
    f"{gdp_tb:.2f}%" if gdp_tb is not None else "N/A"
)

cot2.metric(
    "GDP cao nhất",
    f"{gdp_max:.2f}%" if gdp_max is not None else "N/A"
)

cot3.metric(
    "Lạm phát trung bình",
    f"{lp_tb:.2f}%" if lp_tb is not None else "N/A"
)

cot4.metric(
    "Lạm phát cao nhất",
    f"{lp_max:.2f}%" if lp_max is not None else "N/A"
)

st.divider()

# THIẾT LẬP BIỂU ĐỒ
sns.set_theme(style="whitegrid")

# BIỂU ĐỒ 1 : GDP
st.subheader("1. TỐC ĐỘ TĂNG TRƯỞNG GDP")

fig1, ax1 = plt.subplots(figsize=(12, 4))

sns.lineplot(
    data=gdp_loc,
    x="Nam",
    y="Tang_truong_%",
    marker="o",
    color="#17365D",
    linewidth=2,
    ax=ax1
)

ax1.set_xlabel("Năm")
ax1.set_ylabel("Tăng trưởng GDP (%)")
ax1.set_title("Tăng trưởng GDP Việt Nam")
fig1.tight_layout()

st.pyplot(fig1)
plt.close(fig1)

# BIỂU ĐỒ 2 : LẠM PHÁT
st.subheader("2. TỶ LỆ LẠM PHÁT")

fig2, ax2 = plt.subplots(figsize=(12, 4))

sns.lineplot(
    data=lam_phat_loc,
    x="Nam",
    y="Lam_phat_%",
    marker="o",
    color="#E67E22",
    linewidth=2,
    ax=ax2
)

ax2.set_xlabel("Năm")
ax2.set_ylabel("Lạm phát (%)")
ax2.set_title("Tỷ lệ lạm phát Việt Nam")
fig2.tight_layout()

st.pyplot(fig2)
plt.close(fig2)

# BIỂU ĐỒ 3 : SO SÁNH GDP VÀ LẠM PHÁT
st.subheader("3. SO SÁNH GDP VÀ LẠM PHÁT")

fig3, ax3 = plt.subplots(figsize=(12, 4))

ax3.plot(
    du_lieu_loc["Nam"],
    du_lieu_loc["Tang_truong_%"],
    marker="o",
    color="#17365D",
    label="Tăng trưởng GDP"
)

ax3.plot(
    du_lieu_loc["Nam"],
    du_lieu_loc["Lam_phat_%"],
    marker="s",
    color="#E67E22",
    label="Lạm phát"
)

ax3.set_xlabel("Năm")
ax3.set_ylabel("Tỷ lệ (%)")
ax3.set_title("So sánh tăng trưởng GDP và lạm phát")
ax3.legend()

fig3.tight_layout()
st.pyplot(fig3)
plt.close(fig3)

# BIỂU ĐỒ 4 : MỐI TƯƠNG QUAN
st.subheader("4. MỐI TƯƠNG QUAN GIỮA GDP VÀ LẠM PHÁT")

fig4, ax4 = plt.subplots(figsize=(9, 5))

if len(du_lieu_loc) >= 2:
    sns.regplot(
        data=du_lieu_loc,
        x="Tang_truong_%",
        y="Lam_phat_%",
        scatter_kws={"color": "#2874A6", "s": 60},
        line_kws={"color": "#E74C3C"},
        ax=ax4
    )

    ax4.set_xlabel("Tăng trưởng GDP (%)")
    ax4.set_ylabel("Lạm phát (%)")
    ax4.set_title("Mối tương quan giữa GDP và lạm phát")

    fig4.tight_layout()
    st.pyplot(fig4)
    plt.close(fig4)
else:
    st.info("Cần ít nhất 2 năm dữ liệu để hiển thị biểu đồ tương quan.")

st.divider()

# BẢNG DỮ LIỆU
st.subheader("📋 BẢNG DỮ LIỆU KINH TẾ")

st.dataframe(
    du_lieu_loc.rename(columns={
        "Nam": "Năm",
        "Tang_truong_%": "Tăng trưởng GDP (%)",
        "Lam_phat_%": "Lạm phát (%)"
    }),
    use_container_width=True,
    hide_index=True
)

# CHÂN TRANG
st.divider()

st.caption(
    "Đề tài: Phân tích và trực quan hóa dữ liệu GDP "
    "và lạm phát Việt Nam bằng Python."
)

st.caption("Công cụ sử dụng: Pandas, Matplotlib, Seaborn, Streamlit.")
