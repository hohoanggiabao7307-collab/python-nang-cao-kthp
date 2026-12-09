
# ==========================================
# DASHBOARD PHÂN TÍCH BIẾN ĐỘNG GIÁ CỔ PHIẾU
# XÂY DỰNG BẰNG STREAMLIT
# PHONG CÁCH: PROFESSIONAL FINANCE
# ==========================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ==========================================
# 1. THIẾT LẬP GIAO DIỆN
# ==========================================

st.markdown("""
<style>

/* NỀN TỔNG THỂ */

.stApp {
    background-color: #F5F7FA;
}

/* KHOẢNG CÁCH NỘI DUNG */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* TIÊU ĐỀ CHÍNH */

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #17365D;
    text-align: left;
    margin-bottom: 5px;
    letter-spacing: 0.5px;
}

.sub-title {
    font-size: 14px;
    color: #64748B;
    margin-bottom: 25px;
}

/* TIÊU ĐỀ CÁC KHU VỰC */

.section-title {
    color: #17365D;
    font-size: 21px;
    font-weight: 700;
    border-left: 5px solid #17365D;
    padding-left: 12px;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* THẺ KPI */

div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 18px;
    box-shadow: 0 2px 6px rgba(23, 54, 93, 0.05);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #17365D;
    font-weight: 700;
}

/* ==========================================
   SIDEBAR - SỬA LỖI TRẮNG CHỮ
   ========================================== */

section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div,
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    background-color: #F5F7FA !important;
    color: #17365D !important;
}

/* Toàn bộ văn bản trong sidebar */

section[data-testid="stSidebar"] * {
    color: #17365D !important;
    -webkit-text-fill-color: #17365D !important;
}

/* Tiêu đề và nội dung Markdown */

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] small {
    color: #17365D !important;
}

/* Selectbox */

section[data-testid="stSidebar"] [data-baseweb="select"],
section[data-testid="stSidebar"] [data-baseweb="select"] * {
    background-color: #FFFFFF !important;
    color: #17365D !important;
    -webkit-text-fill-color: #17365D !important;
}

/* Input và Textarea */

section[data-testid="stSidebar"] input,
section[data-testid="stSidebar"] textarea {
    background-color: #FFFFFF !important;
    color: #17365D !important;
    -webkit-text-fill-color: #17365D !important;
}

/* Slider */

section[data-testid="stSidebar"] [data-testid="stSlider"],
section[data-testid="stSidebar"] [data-testid="stSlider"] * {
    color: #17365D !important;
}

/* Radio */

section[data-testid="stSidebar"] [data-testid="stRadio"],
section[data-testid="stSidebar"] [data-testid="stRadio"] * {
    color: #17365D !important;
}

/* Đường viền sidebar */

section[data-testid="stSidebar"] {
    border-right: 1px solid #E2E8F0 !important;
}

/* NÚT BẤM */

.stButton button {
    background-color: #17365D;
    color: #FFFFFF;
    border-radius: 7px;
    border: none;
}

/* BẢNG DỮ LIỆU */

div[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 8px;
}

/* ĐƯỜNG PHÂN CÁCH */

hr {
    border-color: #DCE3EC;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. ĐỌC VÀ XỬ LÝ DỮ LIỆU
# ==========================================

@st.cache_data
def doc_du_lieu():

    du_lieu = pd.read_csv(
        "abc-2.csv",
        header=None
    )

    du_lieu.columns = [
        "Giá 1", "Giá 2", "Giá 3",
        "Giá 4", "Giá 5", "Giá 6", "Giá 7"
    ]

    for cot in du_lieu.columns:
        du_lieu[cot] = pd.to_numeric(
            du_lieu[cot],
            errors="coerce"
        )

    du_lieu = du_lieu.dropna().reset_index(drop=True)

    du_lieu.insert(
        0,
        "Quan sát",
        range(1, len(du_lieu) + 1)
    )

    return du_lieu


try:

    data = doc_du_lieu()

except FileNotFoundError:

    st.error(
        "Không tìm thấy file abc-2.csv. "
        "Hãy đặt file dữ liệu cùng thư mục với app.py."
    )

    st.stop()


if data.empty:
    st.error("Dữ liệu không có dòng hợp lệ để phân tích.")
    st.stop()


# ==========================================
# 3. KHAI BÁO CÁC CỘT GIÁ VÀ MÀU SẮC
# ==========================================

price_columns = [
    "Giá 1", "Giá 2", "Giá 3",
    "Giá 4", "Giá 5", "Giá 6", "Giá 7"
]

bang_mau_cot_gia = {
    "Giá 1": "#17365D",
    "Giá 2": "#16A36A",
    "Giá 3": "#E59A23",
    "Giá 4": "#8B5CF6",
    "Giá 5": "#DC4545",
    "Giá 6": "#0891B2",
    "Giá 7": "#64748B"
}


# ==========================================
# 4. TIÊU ĐỀ DASHBOARD
# ==========================================

st.markdown(
    '<div class="main-title">'
    'DASHBOARD PHÂN TÍCH BIẾN ĐỘNG GIÁ CỔ PHIẾU'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'STOCK ANALYTICS | FINANCIAL DATA ANALYSIS'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    "Dashboard phân tích dữ liệu gồm "
    f"**{len(data)} quan sát** và "
    f"**{len(price_columns)} cột giá**, "
    "hỗ trợ thống kê mô tả và trực quan hóa biến động."
)

st.divider()


# ==========================================
# 5. KIỂM TRA DỮ LIỆU
# ==========================================

st.markdown("### THÔNG TIN DỮ LIỆU")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Số quan sát",
    len(data)
)

col2.metric(
    "Số cột giá",
    len(price_columns)
)

col3.metric(
    "Số giá trị thiếu",
    int(data[price_columns].isna().sum().sum())
)

st.success("Đọc dữ liệu thành công!")


# ==========================================
# 6. BẢNG ĐIỀU KHIỂN TƯƠNG TÁC
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">1. BẢNG ĐIỀU KHIỂN</div>',
    unsafe_allow_html=True
)

col_control1, col_control2 = st.columns([1, 2])

with col_control1:

    selected_price = st.selectbox(
        "Chọn cột giá cần phân tích:",
        price_columns
    )

with col_control2:

    observation_range = st.slider(
        "Chọn khoảng quan sát:",
        min_value=1,
        max_value=len(data),
        value=(1, len(data))
    )


du_lieu_loc = data[
    (data["Quan sát"] >= observation_range[0]) &
    (data["Quan sát"] <= observation_range[1])
].copy()


# ==========================================
# 7. NĂM THẺ KPI
# ==========================================

st.markdown(
    '<div class="section-title">2. THỐNG KÊ TỔNG QUAN</div>',
    unsafe_allow_html=True
)

gia_duoc_chon = du_lieu_loc[selected_price]

gia_trung_binh = gia_duoc_chon.mean()
gia_cao_nhat = gia_duoc_chon.max()
gia_thap_nhat = gia_duoc_chon.min()
do_lech_chuan = gia_duoc_chon.std()


if len(gia_duoc_chon) >= 2 and gia_duoc_chon.iloc[0] != 0:

    muc_thay_doi = (
        (gia_duoc_chon.iloc[-1] - gia_duoc_chon.iloc[0])
        / gia_duoc_chon.iloc[0]
    ) * 100

else:

    muc_thay_doi = np.nan


kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

kpi1.metric(
    "Giá trung bình",
    f"{gia_trung_binh:,.2f}"
)

kpi2.metric(
    "Giá cao nhất",
    f"{gia_cao_nhat:,.2f}"
)

kpi3.metric(
    "Giá thấp nhất",
    f"{gia_thap_nhat:,.2f}"
)

kpi4.metric(
    "Độ lệch chuẩn",
    f"{do_lech_chuan:,.2f}"
)

kpi5.metric(
    "Mức thay đổi giá",
    f"{muc_thay_doi:+.2f}%"
    if pd.notna(muc_thay_doi)
    else "Không xác định"
)


# ==========================================
# 8. BẢNG DỮ LIỆU
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">3. BẢNG DỮ LIỆU</div>',
    unsafe_allow_html=True
)

so_dong_hien_thi = st.slider(
    "Số dòng dữ liệu muốn hiển thị:",
    min_value=1,
    max_value=len(du_lieu_loc),
    value=min(20, len(du_lieu_loc)),
    step=1
)

st.dataframe(
    du_lieu_loc.head(so_dong_hien_thi),
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 9. BIỂU ĐỒ PHÂN TÍCH CỘT GIÁ ĐƯỢC CHỌN
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">4. PHÂN TÍCH BIẾN ĐỘNG GIÁ</div>',
    unsafe_allow_html=True
)

st.markdown(
    f"Biểu đồ biến động của **{selected_price}** "
    f"trong khoảng quan sát "
    f"**{observation_range[0]}–{observation_range[1]}**."
)


fig, ax = plt.subplots(figsize=(12, 5))

fig.patch.set_facecolor("#FFFFFF")
ax.set_facecolor("#FFFFFF")

ax.plot(
    du_lieu_loc["Quan sát"],
    du_lieu_loc[selected_price],
    color=bang_mau_cot_gia[selected_price],
    linewidth=1.8,
    label=selected_price
)

ax.axhline(
    gia_trung_binh,
    color="#DC4545",
    linestyle="--",
    linewidth=1.5,
    label="Giá trung bình"
)

ax.set_title(
    f"BIỂU ĐỒ BIẾN ĐỘNG {selected_price.upper()}",
    color="#17365D",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax.set_xlabel(
    "Số thứ tự quan sát",
    color="#334155"
)

ax.set_ylabel(
    "Giá trị",
    color="#334155"
)

ax.grid(
    True,
    linestyle="--",
    alpha=0.2
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.legend(frameon=True)

fig.tight_layout()

st.pyplot(fig)
plt.close(fig)


# ==========================================
# 10. BIỂU ĐỒ SO SÁNH 7 CỘT GIÁ
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">5. SO SÁNH BIẾN ĐỘNG 7 CỘT GIÁ</div>',
    unsafe_allow_html=True
)


# ------------------------------------------
# BIỂU ĐỒ 1: GIÁ TRỊ GỐC
# ------------------------------------------

st.markdown("### 5.1. So sánh giá trị gốc")

fig1, ax1 = plt.subplots(figsize=(13, 5))

fig1.patch.set_facecolor("#FFFFFF")
ax1.set_facecolor("#FFFFFF")


for cot_gia in price_columns:

    ax1.plot(
        du_lieu_loc["Quan sát"],
        du_lieu_loc[cot_gia],
        label=cot_gia,
        color=bang_mau_cot_gia[cot_gia],
        linewidth=1.5
    )


ax1.set_title(
    "SO SÁNH GIÁ TRỊ GỐC CỦA 7 CỘT GIÁ",
    color="#17365D",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax1.set_xlabel("Số thứ tự quan sát")
ax1.set_ylabel("Giá trị")

ax1.grid(True, linestyle="--", alpha=0.2)

ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

ax1.legend(
    title="CÁC CỘT GIÁ",
    ncol=4,
    fontsize=9,
    title_fontsize=10,
    frameon=True
)

fig1.tight_layout()

st.pyplot(fig1)
plt.close(fig1)


# ------------------------------------------
# BIỂU ĐỒ 2: CHỈ SỐ CHUẨN HÓA
# ------------------------------------------

st.markdown("### 5.2. So sánh chỉ số chuẩn hóa")

fig2, ax2 = plt.subplots(figsize=(13, 5))

fig2.patch.set_facecolor("#FFFFFF")
ax2.set_facecolor("#FFFFFF")


for cot_gia in price_columns:

    gia_tri = du_lieu_loc[cot_gia]

    gia_tri_dau = gia_tri.iloc[0]

    if gia_tri_dau == 0:

        st.warning(
            f"Không thể chuẩn hóa {cot_gia} "
            "vì giá trị đầu tiên bằng 0."
        )

        continue

    chi_so_chuan_hoa = (
        gia_tri / gia_tri_dau
    ) * 100

    ax2.plot(
        du_lieu_loc["Quan sát"],
        chi_so_chuan_hoa,
        label=cot_gia,
        color=bang_mau_cot_gia[cot_gia],
        linewidth=1.5
    )


ax2.axhline(
    100,
    color="#DC4545",
    linestyle="--",
    linewidth=1.3,
    label="Mốc cơ sở = 100"
)

ax2.set_title(
    "SO SÁNH CHỈ SỐ CHUẨN HÓA CỦA 7 CỘT GIÁ",
    color="#17365D",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax2.set_xlabel("Số thứ tự quan sát")
ax2.set_ylabel("Chỉ số chuẩn hóa")

ax2.grid(True, linestyle="--", alpha=0.2)

ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

ax2.legend(
    title="CÁC CỘT GIÁ",
    ncol=4,
    fontsize=9,
    title_fontsize=10,
    frameon=True
)

ax2.text(
    0.5,
    -0.18,
    "Chỉ số tại quan sát đầu tiên được chọn = 100",
    transform=ax2.transAxes,
    ha="center",
    fontsize=9,
    color="#64748B"
)

fig2.tight_layout()

st.pyplot(fig2)
plt.close(fig2)


# ==========================================
# 11. GHI CHÚ PHÂN TÍCH
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">6. GHI CHÚ PHÂN TÍCH</div>',
    unsafe_allow_html=True
)

st.markdown("""
- Các chỉ tiêu thống kê được tính theo khoảng quan sát đã lựa chọn.
- Độ lệch chuẩn sử dụng độ lệch chuẩn mẫu.
- Chỉ số chuẩn hóa lấy giá trị đầu tiên trong khoảng được chọn làm mốc 100.
- Chỉ số chuẩn hóa phục vụ so sánh biến động tương đối, không phải tỷ suất sinh lời thực tế.
- Dữ liệu được đánh số theo thứ tự quan sát, không có thông tin ngày giao dịch hoặc mã chứng khoán cụ thể.
""")

st.divider()

st.markdown(
    """
    <div style="
        text-align: center;
        color: #64748B;
        font-size: 12px;
        padding: 10px;
    ">
        STOCK ANALYTICS DASHBOARD
        <br>
        Built with Python, Pandas, NumPy, Matplotlib and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
