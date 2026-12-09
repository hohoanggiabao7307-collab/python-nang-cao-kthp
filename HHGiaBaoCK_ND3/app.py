# NỘI DUNG 3 - PHÂN TÍCH VÀ DỰ ĐOÁN CHOLESTEROL
# ỨNG DỤNG XÂY DỰNG BẰNG STREAMLIT

import joblib
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# 1. CẤU HÌNH TRANG

# 2. ĐỌC DỮ LIỆU VÀ MÔ HÌNH

@st.cache_data
def doc_du_lieu(duong_dan):
    du_lieu = pd.read_csv(duong_dan)
    cac_cot_can_co = {"age", "bmi", "chol"}

    if not cac_cot_can_co.issubset(du_lieu.columns):
        raise ValueError(
            "health.csv phải có đủ ba cột: age, bmi và chol."
        )

    return du_lieu


@st.cache_resource
def doc_mo_hinh(duong_dan):
    return joblib.load(duong_dan)


try:
    df = doc_du_lieu("health.csv")
    cac_mo_hinh = doc_mo_hinh("mo_hinh_hoi_quy.pkl")

    mo_hinh_theo_tuoi = cac_mo_hinh["theo_tuoi"]
    mo_hinh_theo_BMI = cac_mo_hinh["theo_BMI"]
    mo_hinh_ket_hop = cac_mo_hinh["ket_hop"]

except FileNotFoundError as loi:
    st.error(
        "Không tìm thấy tệp dữ liệu hoặc mô hình. "
        "Hãy đặt health.csv và mo_hinh_hoi_quy.pkl cùng thư mục với app.py."
    )
    st.code(str(loi))
    st.stop()

except Exception as loi:
    st.error("Không thể tải dữ liệu hoặc mô hình.")
    st.exception(loi)
    st.stop()


# 3. TÍNH TOÁN KẾT QUẢ ĐÁNH GIÁ

@st.cache_data
def tinh_ket_qua_danh_gia(du_lieu):
    du_lieu_huan_luyen, du_lieu_kiem_tra = train_test_split(
        du_lieu,
        test_size=0.2,
        random_state=42
    )

    gia_tri_thuc_te = du_lieu_kiem_tra["chol"]

    # Huấn luyện lại các mô hình trên đúng tập huấn luyện
    # để bảng đánh giá tái lập đúng kết quả trong Notebook.
    mo_hinh_1 = __import__(
        "sklearn.linear_model", fromlist=["LinearRegression"]
    ).LinearRegression()
    mo_hinh_2 = __import__(
        "sklearn.linear_model", fromlist=["LinearRegression"]
    ).LinearRegression()
    mo_hinh_3 = __import__(
        "sklearn.linear_model", fromlist=["LinearRegression"]
    ).LinearRegression()

    mo_hinh_1.fit(
        du_lieu_huan_luyen[["age"]],
        du_lieu_huan_luyen["chol"]
    )
    mo_hinh_2.fit(
        du_lieu_huan_luyen[["bmi"]],
        du_lieu_huan_luyen["chol"]
    )
    mo_hinh_3.fit(
        du_lieu_huan_luyen[["age", "bmi"]],
        du_lieu_huan_luyen["chol"]
    )

    cac_du_doan = {
        "Mô hình theo tuổi": mo_hinh_1.predict(
            du_lieu_kiem_tra[["age"]]
        ),
        "Mô hình theo BMI": mo_hinh_2.predict(
            du_lieu_kiem_tra[["bmi"]]
        ),
        "Mô hình kết hợp": mo_hinh_3.predict(
            du_lieu_kiem_tra[["age", "bmi"]]
        )
    }

    bang_danh_gia = []

    for ten, gia_tri_du_doan in cac_du_doan.items():
        mse = mean_squared_error(
            gia_tri_thuc_te, gia_tri_du_doan
        )

        bang_danh_gia.append({
            "Mô hình": ten,
            "MAE": mean_absolute_error(
                gia_tri_thuc_te, gia_tri_du_doan
            ),
            "MSE": mse,
            "RMSE": np.sqrt(mse),
            "R²": r2_score(
                gia_tri_thuc_te, gia_tri_du_doan
            )
        })

    return (
        pd.DataFrame(bang_danh_gia).set_index("Mô hình"),
        du_lieu_kiem_tra,
        gia_tri_thuc_te,
        cac_du_doan
    )


bang_danh_gia, du_lieu_kiem_tra, gia_tri_thuc_te, cac_du_doan = (
    tinh_ket_qua_danh_gia(df)
)


# 4. TIÊU ĐỀ VÀ THANH ĐIỀU HƯỚNG

st.title("📊 PHÂN TÍCH VÀ DỰ ĐOÁN CHOLESTEROL")
st.caption(
    "Ứng dụng hồi quy tuyến tính với dữ liệu Age, BMI và Cholesterol"
)

trang = st.sidebar.radio(
    "ĐIỀU HƯỚNG",
    [
        "Tổng quan",
        "Phân tích dữ liệu",
        "Đánh giá mô hình",
        "Dự đoán Cholesterol"
    ]
)

st.sidebar.divider()
st.sidebar.info(
    "Ứng dụng phục vụ mục đích học tập và mô phỏng. "
    "Kết quả không dùng để chẩn đoán sức khỏe."
)


# 5. TRANG TỔNG QUAN

if trang == "Tổng quan":

    st.header("Tổng quan đề tài")

    st.markdown(
        """
        Ứng dụng sử dụng **mô hình hồi quy tuyến tính** để phân tích
        mối quan hệ giữa tuổi, BMI và Cholesterol. Ba mô hình được
        xây dựng và so sánh:

        - Mô hình 1: sử dụng tuổi để dự đoán Cholesterol.
        - Mô hình 2: sử dụng BMI để dự đoán Cholesterol.
        - Mô hình 3: kết hợp tuổi và BMI để dự đoán Cholesterol.
        """
    )

    cot_1, cot_2, cot_3 = st.columns(3)
    cot_1.metric("Số quan sát", len(df))
    cot_2.metric("Số biến", len(df.columns))
    cot_3.metric("Số mô hình", 3)

    st.subheader("Dữ liệu được sử dụng")
    st.dataframe(df, use_container_width=True)

    st.subheader("Thống kê mô tả")
    st.dataframe(
        df.describe().round(3),
        use_container_width=True
    )


# 6. TRANG PHÂN TÍCH DỮ LIỆU

elif trang == "Phân tích dữ liệu":

    st.header("Phân tích và trực quan hóa dữ liệu")

    st.subheader("1. Thống kê mô tả")
    st.dataframe(
        df.describe().round(3),
        use_container_width=True
    )

    st.subheader("2. Kiểm tra chất lượng dữ liệu")

    cot_1, cot_2 = st.columns(2)
    cot_1.metric(
        "Giá trị thiếu",
        int(df.isnull().sum().sum())
    )
    cot_2.metric(
        "Dòng trùng lặp",
        int(df.duplicated().sum())
    )

    st.subheader("3. Ma trận tương quan")

    ma_tran_tuong_quan = df.corr(numeric_only=True)

    hinh, truc = plt.subplots(figsize=(7, 5))
    sns.heatmap(
        ma_tran_tuong_quan,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
        square=True,
        ax=truc
    )
    truc.set_title("Ma trận tương quan giữa Age, BMI và Cholesterol")
    st.pyplot(hinh)
    plt.close(hinh)

    st.subheader("4. Mối quan hệ giữa các biến")

    cot_1, cot_2 = st.columns(2)

    with cot_1:
        hinh, truc = plt.subplots(figsize=(6, 4))
        sns.scatterplot(
            data=df, x="age", y="chol", s=80, ax=truc
        )
        truc.set_title("Mối quan hệ giữa Tuổi và Cholesterol")
        truc.set_xlabel("Tuổi")
        truc.set_ylabel("Cholesterol")
        truc.grid(alpha=0.3)
        st.pyplot(hinh)
        plt.close(hinh)

    with cot_2:
        hinh, truc = plt.subplots(figsize=(6, 4))
        sns.scatterplot(
            data=df, x="bmi", y="chol", s=80, ax=truc
        )
        truc.set_title("Mối quan hệ giữa BMI và Cholesterol")
        truc.set_xlabel("BMI")
        truc.set_ylabel("Cholesterol")
        truc.grid(alpha=0.3)
        st.pyplot(hinh)
        plt.close(hinh)


# 7. TRANG ĐÁNH GIÁ MÔ HÌNH

elif trang == "Đánh giá mô hình":

    st.header("Đánh giá và so sánh các mô hình")

    st.markdown(
        """
        Dữ liệu được chia thành 80% tập huấn luyện và 20% tập kiểm tra,
        sử dụng `random_state = 42` để có thể tái lập kết quả.
        """
    )

    cot_1, cot_2 = st.columns(2)
    cot_1.metric("Dữ liệu huấn luyện", len(df) - len(du_lieu_kiem_tra))
    cot_2.metric("Dữ liệu kiểm tra", len(du_lieu_kiem_tra))

    st.subheader("1. Bảng chỉ số đánh giá")
    st.dataframe(
        bang_danh_gia.round(4),
        use_container_width=True
    )

    ten_tot_nhat = bang_danh_gia["MAE"].idxmin()
    st.success(
        f"Theo tập kiểm tra hiện tại, {ten_tot_nhat} "
        "có MAE thấp nhất."
    )

    st.caption(
        "MAE, MSE và RMSE càng thấp càng tốt. "
        "R² càng cao càng tốt. Tập kiểm tra chỉ có 4 quan sát "
        "nên các chỉ số có thể biến động đáng kể."
    )

    st.subheader("2. So sánh giá trị thực tế và dự đoán")

    hinh, cac_truc = plt.subplots(1, 3, figsize=(16, 4))

    for truc, (ten, gia_tri_du_doan) in zip(
        cac_truc, cac_du_doan.items()
    ):
        truc.scatter(
            gia_tri_thuc_te,
            gia_tri_du_doan,
            s=70,
            label="Giá trị dự đoán"
        )

        gia_tri_min = min(
            gia_tri_thuc_te.min(),
            gia_tri_du_doan.min()
        )
        gia_tri_max = max(
            gia_tri_thuc_te.max(),
            gia_tri_du_doan.max()
        )

        truc.plot(
            [gia_tri_min, gia_tri_max],
            [gia_tri_min, gia_tri_max],
            linestyle="--",
            label="Dự đoán hoàn hảo"
        )
        truc.set_title(ten)
        truc.set_xlabel("Cholesterol thực tế")
        truc.set_ylabel("Cholesterol dự đoán")
        truc.grid(alpha=0.3)

    hinh.tight_layout()
    st.pyplot(hinh)
    plt.close(hinh)

    st.subheader("3. So sánh sai số dự đoán")

    bang_sai_so = pd.DataFrame({
        ten: gia_tri_thuc_te.to_numpy() - gia_tri_du_doan
        for ten, gia_tri_du_doan in cac_du_doan.items()
    })

    hinh, truc = plt.subplots(figsize=(10, 5))
    bang_sai_so.plot(
        kind="bar",
        width=0.8,
        ax=truc
    )
    truc.axhline(y=0, linestyle="--", linewidth=1)
    truc.set_title("So sánh sai số dự đoán của ba mô hình")
    truc.set_xlabel("Quan sát kiểm tra")
    truc.set_ylabel("Sai số dự đoán")
    truc.tick_params(axis="x", rotation=0)
    truc.grid(axis="y", alpha=0.3)
    hinh.tight_layout()
    st.pyplot(hinh)
    plt.close(hinh)


# 8. TRANG DỰ ĐOÁN CHOLESTEROL

elif trang == "Dự đoán Cholesterol":

    st.header("Dự đoán Cholesterol")
    st.write(
        "Nhập thông tin bên dưới. Hệ thống sẽ tính BMI "
        "và sử dụng mô hình hồi quy đã huấn luyện để dự đoán."
    )

    cot_1, cot_2 = st.columns(2)

    with cot_1:
        tuoi = st.number_input(
            "Tuổi",
            min_value=1,
            max_value=120,
            value=25,
            step=1
        )

        chieu_cao = st.number_input(
            "Chiều cao (cm)",
            min_value=50.0,
            max_value=250.0,
            value=170.0,
            step=1.0
        )

        can_nang = st.number_input(
            "Cân nặng (kg)",
            min_value=2.0,
            max_value=300.0,
            value=60.0,
            step=1.0
        )

    with cot_2:
        ten_mo_hinh = st.selectbox(
            "Lựa chọn mô hình",
            [
                "Mô hình kết hợp",
                "Mô hình theo tuổi",
                "Mô hình theo BMI"
            ]
        )

        st.write(" ")
        st.write(" ")
        st.info(
            "BMI được tính tự động từ chiều cao và cân nặng."
        )

    chi_so_BMI = can_nang / ((chieu_cao / 100) ** 2)

    if chi_so_BMI < 18.5:
        phan_loai_BMI = "Thiếu cân"
    elif chi_so_BMI < 25:
        phan_loai_BMI = "Bình thường"
    elif chi_so_BMI < 30:
        phan_loai_BMI = "Thừa cân"
    else:
        phan_loai_BMI = "Béo phì"

    cot_1, cot_2 = st.columns(2)
    cot_1.metric("Chỉ số BMI", f"{chi_so_BMI:.2f}")
    cot_2.metric("Phân loại BMI tham khảo", phan_loai_BMI)

    if st.button(
        "THỰC HIỆN DỰ ĐOÁN",
        type="primary",
        use_container_width=True
    ):

        if ten_mo_hinh == "Mô hình theo tuổi":
            du_lieu_dau_vao = pd.DataFrame({
                "age": [tuoi]
            })
            mo_hinh_su_dung = mo_hinh_theo_tuoi

        elif ten_mo_hinh == "Mô hình theo BMI":
            du_lieu_dau_vao = pd.DataFrame({
                "bmi": [chi_so_BMI]
            })
            mo_hinh_su_dung = mo_hinh_theo_BMI

        else:
            du_lieu_dau_vao = pd.DataFrame({
                "age": [tuoi],
                "bmi": [chi_so_BMI]
            })
            mo_hinh_su_dung = mo_hinh_ket_hop

        ket_qua_du_doan = mo_hinh_su_dung.predict(
            du_lieu_dau_vao
        )[0]

        st.subheader("Kết quả dự đoán")
        st.metric(
            "Cholesterol dự đoán",
            f"{ket_qua_du_doan:.4f}"
        )

        # Cảnh báo nếu đầu vào nằm ngoài phạm vi dữ liệu quan sát
        ngoai_pham_vi = (
            tuoi < df["age"].min()
            or tuoi > df["age"].max()
            or chi_so_BMI < df["bmi"].min()
            or chi_so_BMI > df["bmi"].max()
        )

        if ngoai_pham_vi:
            st.warning(
                "Tuổi hoặc BMI nằm ngoài phạm vi dữ liệu đã quan sát. "
                "Kết quả là ngoại suy và có thể kém tin cậy."
            )

        st.caption(
            "Kết quả chỉ phục vụ mục đích học tập và mô phỏng, "
            "không phải kết quả xét nghiệm hay công cụ chẩn đoán."
        )


# 9. CHÂN TRANG

st.divider()
st.caption(
    "NỘI DUNG 3 | Mô hình hồi quy tuyến tính dự đoán Cholesterol"
)
