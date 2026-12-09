from pathlib import Path
import os
import runpy
import streamlit as st

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Dự án Python nâng cao",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background-color: #17365D;
}
section[data-testid="stSidebar"] * {
    color: white;
}
.brand {
    font-size: 22px;
    font-weight: 800;
    color: #17365D;
    margin-bottom: 0;
}
.brand-sub {
    color: #64748B;
    font-size: 13px;
    margin-top: 2px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🔬 PYTHON NÂNG CAO")
    st.caption("Mô phỏng và phân tích dữ liệu")
    st.divider()
    muc = st.radio(
        "ĐIỀU HƯỚNG NỘI DUNG",
        [
            "Nội dung 1 – Chuyển động Brown",
            "Nội dung 2 – Dashboard giá cổ phiếu",
            "Nội dung 3 – Hồi quy tuyến tính",
            "Nội dung 4 – GDP và lạm phát",
        ],
    )
    st.divider()
    st.caption("Sản phẩm học phần Python nâng cao")

mapping = {
    "Nội dung 1 – Chuyển động Brown": "HHGiaBaoCK_ND1",
    "Nội dung 2 – Dashboard giá cổ phiếu": "HHGiaBaoCK_ND2",
    "Nội dung 3 – Hồi quy tuyến tính": "HHGiaBaoCK_ND3",
    "Nội dung 4 – GDP và lạm phát": "HHGiaBaoCK_ND4",
}

folder = ROOT / mapping[muc]
script = folder / "app.py"

if not script.exists():
    st.error(f"Không tìm thấy ứng dụng: {script}")
else:
    old_cwd = Path.cwd()
    try:
        os.chdir(folder)
        runpy.run_path(str(script), run_name="__main__")
    except Exception as exc:
        st.error("Ứng dụng gặp lỗi khi khởi chạy.")
        st.exception(exc)
    finally:
        os.chdir(old_cwd)

# Điều chỉnh màu thanh bên theo nội dung đang mở.
# Nội dung 2 tự đặt sidebar nền trắng, vì vậy cần đổi màu chữ sang xanh đậm
# và đặt CSS sau khi chạy ứng dụng con để tránh xung đột thứ tự CSS.
if muc == "Nội dung 2 – Dashboard giá cổ phiếu":
    st.markdown("""
    <style>
    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] > div {
        background-color: #FFFFFF !important;
        border-right: 1px solid #E2E8F0;
    }
    section[data-testid="stSidebar"] * {
        color: #17365D !important;
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label,
    section[data-testid="stSidebar"] [data-testid="stWidgetLabel"] {
        color: #17365D !important;
    }
    section[data-testid="stSidebar"] input,
    section[data-testid="stSidebar"] textarea,
    section[data-testid="stSidebar"] select {
        color: #17365D !important;
        background-color: #FFFFFF !important;
    }
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #17365D !important;
    }
    </style>
    """, unsafe_allow_html=True)

