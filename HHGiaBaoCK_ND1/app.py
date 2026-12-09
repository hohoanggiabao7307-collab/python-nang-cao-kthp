
from pathlib import Path
import streamlit as st

# ==========================================
# 1. CẤU HÌNH WEBSITE
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
VIDEO_DIR = BASE_DIR / "videos"

# ==========================================
# 2. TIÊU ĐỀ WEBSITE
# ==========================================

st.title("DỰ ÁN LẬP TRÌNH PYTHON NÂNG CAO")
st.caption("Mô phỏng và phân tích dữ liệu bằng Python")

st.divider()

# ==========================================
# 3. TẠO CÁC TAB
# ==========================================

# ==========================================
# TAB 1: CHUYỂN ĐỘNG BROWN
# ==========================================


st.title("MÔ PHỎNG CHUYỂN ĐỘNG BROWN")

st.write(
    "Nghiên cứu và mô phỏng chuyển động ngẫu nhiên "
    "của các hạt bụi trong môi trường chất khí."
)

st.divider()

# --------------------------------------
# 1. GIỚI THIỆU
# --------------------------------------

st.header("1. Giới thiệu đề tài")

st.write(
    """
    Chuyển động Brown là hiện tượng chuyển động hỗn loạn,
    không ngừng và không theo một hướng cố định của các
    hạt nhỏ khi chúng nằm trong môi trường chất lỏng hoặc chất khí.

    Hiện tượng này có liên quan đến sự va chạm liên tục,
    không cân bằng của các phân tử môi trường với hạt đang chuyển động.
    """
)

st.write(
    """
    Trong dự án này, chương trình sử dụng Python để xây dựng
    mô hình mô phỏng chuyển động của các hạt bụi trong không gian
    ba chiều. Qua đó, người quan sát có thể theo dõi quỹ đạo
    chuyển động và sự thay đổi vị trí của các hạt theo thời gian.
    """
)

# --------------------------------------
# 2. CƠ SỞ LÝ THUYẾT
# --------------------------------------

st.header("2. Cơ sở lý thuyết")

with st.expander("2.1. Khái niệm chuyển động Brown", expanded=True):

    st.write(
        """
        Chuyển động Brown là chuyển động ngẫu nhiên của các hạt
        nhỏ lơ lửng trong môi trường chất lưu. Chuyển động này
        xuất hiện do tác động tổng hợp của các va chạm phân tử
        từ môi trường xung quanh.

        Do các va chạm xảy ra liên tục và không đồng đều,
        hạt không di chuyển theo một quỹ đạo thẳng cố định
        mà thay đổi hướng và vị trí một cách khó dự đoán.
        """
    )

with st.expander("2.2. Đặc điểm của chuyển động Brown"):

    st.markdown(
        """
        - **Tính ngẫu nhiên:** Hướng và độ dịch chuyển thay đổi
          theo thời gian.
        - **Tính liên tục:** Hạt luôn chịu tác động của môi trường.
        - **Quỹ đạo phức tạp:** Đường đi có nhiều đoạn gấp khúc,
          không theo một hướng xác định.
        - **Tính ba chiều:** Trong không gian thực, hạt có thể
          dịch chuyển theo các phương X, Y và Z.
        """
    )

with st.expander("2.3. Mô hình toán học khái quát"):

    st.write(
        """
        Trong mô hình Brown, vị trí của hạt tại thời điểm tiếp theo
        được xác định từ vị trí hiện tại và một bước dịch chuyển
        ngẫu nhiên.
        """
    )

    st.latex(
        r"\mathbf{r}_{t+\Delta t}"
        r"=\mathbf{r}_t+\Delta\mathbf{r}"
    )

    st.write(
        "Trong không gian ba chiều, công thức được biểu diễn:"
    )

    st.latex(
        r"\begin{cases}"
        r"x_{t+\Delta t}=x_t+\Delta x\\"
        r"y_{t+\Delta t}=y_t+\Delta y\\"
        r"z_{t+\Delta t}=z_t+\Delta z"
        r"\end{cases}"
    )

    st.write("Trong đó:")

    st.markdown(
        """
        - **rₜ:** Vị trí của hạt tại thời điểm hiện tại.
        - **Δr:** Vector độ dịch chuyển ngẫu nhiên.
        - **Δt:** Khoảng thời gian mô phỏng.
        - **x, y, z:** Tọa độ của hạt trong không gian ba chiều.
        """
    )

# --------------------------------------
# 3. PHƯƠNG PHÁP MÔ PHỎNG
# --------------------------------------

st.header("3. Phương pháp mô phỏng")

st.write(
    """
    Chương trình sử dụng ngôn ngữ Python để mô phỏng quỹ đạo
    chuyển động của các hạt bụi trong không gian ba chiều.
    Ở mỗi bước thời gian, vị trí hạt được cập nhật thông qua
    các độ dịch chuyển ngẫu nhiên theo ba trục tọa độ.
    """
)

st.subheader("3.1. Công cụ và thư viện")

st.markdown(
    """
    | Công cụ / thư viện | Vai trò |
    |---|---|
    | Python | Ngôn ngữ lập trình chính |
    | NumPy | Tính toán và xử lý dữ liệu số |
    | Matplotlib | Xây dựng đồ thị và hoạt ảnh |
    | FFmpeg | Hỗ trợ xuất video MP4 |
    | Streamlit | Xây dựng giao diện website |
    """
)

st.subheader("3.2. Thông số mô phỏng")

col1, col2, col3 = st.columns(3)

col1.metric("Kích thước hộp", "10 × 10 × 10")
col2.metric("Số khung hình", "1.350")
col3.metric("Tốc độ khung hình", "15 FPS")

col4, col5, col6 = st.columns(3)

col4.metric("Hệ số khuếch tán", "0,25")
col5.metric("Bước thời gian", "0,02")
col6.metric("Random Seed", "42")

st.caption(
    "Các thông số được thiết lập trong chương trình mô phỏng."
)

st.divider()

# --------------------------------------
# 4. MÔ PHỎNG TRỰC QUAN
# --------------------------------------

st.header("4. Mô phỏng trực quan")

st.write(
    """
    Người dùng có thể lựa chọn số lượng hạt bụi từ 1 đến 5.
    Chương trình sẽ tự động hiển thị video mô phỏng tương ứng.
    """
)

so_hat = st.select_slider(
    "Lựa chọn số lượng hạt bụi:",
    options=[1, 2, 3, 4, 5],
    value=5
)

video_path = VIDEO_DIR / f"brownian_vid_{so_hat}.mp4"

st.info(
    f"Đang quan sát mô phỏng chuyển động của {so_hat} hạt bụi."
)

if video_path.exists():

    st.video(str(video_path))

else:

    st.error(
        f"Không tìm thấy video: {video_path}. "
        "Vui lòng kiểm tra thư mục videos."
    )

st.subheader("Ý nghĩa các hình chiếu")

col_xy, col_yz, col_xz = st.columns(3)

with col_xy:

    st.markdown("**Hình chiếu XY**")

    st.write(
        "Quan sát vị trí và quỹ đạo chuyển động "
        "của hạt trên mặt phẳng XY."
    )

with col_yz:

    st.markdown("**Hình chiếu YZ**")

    st.write(
        "Quan sát sự thay đổi vị trí của hạt "
        "trên mặt phẳng YZ."
    )

with col_xz:

    st.markdown("**Hình chiếu XZ**")

    st.write(
        "Quan sát sự thay đổi vị trí của hạt "
        "trên mặt phẳng XZ."
    )

st.divider()

# --------------------------------------
# 5. KẾT QUẢ VÀ NHẬN XÉT
# --------------------------------------

st.header("5. Kết quả và nhận xét")

st.write(
    """
    Thông qua video mô phỏng, có thể quan sát được các hạt bụi
    thay đổi vị trí liên tục trong không gian ba chiều.
    Quỹ đạo của mỗi hạt có dạng đường gấp khúc và không
    thể hiện một hướng chuyển động cố định.
    """
)

st.subheader("Một số nhận xét")

st.markdown(
    """
    - Các hạt có quỹ đạo chuyển động khác nhau.
    - Vị trí của từng hạt thay đổi theo thời gian.
    - Các hình chiếu XY, YZ và XZ giúp quan sát chuyển động
      từ nhiều góc độ.
    - Khi tăng số lượng hạt, việc quan sát đồng thời
      nhiều quỹ đạo trở nên trực quan hơn.
    """
)

st.success(
    "Hoàn thành phần mô phỏng chuyển động Brown."
)

# ==========================================
# TAB 2: DASHBOARD CỔ PHIẾU
# ==========================================
