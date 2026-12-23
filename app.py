
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# 2. TẠO DỮ LIỆU
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [9, 8, 10, 7, 8, 9, 8, 7, 9, 10],
    "Giua_ky": [8, 7, 9, 8, 7, 6, 9, 8, 7, 9],
    "Cuoi_ky": [9, 8, 8, 9, 8, 7, 9, 8, 8, 10],


df = 'pd.DataFrame(data):'

# 3. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
)

# 4. XẾP LOẠI
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. TIÊU ĐỀ
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm sinh viên")
st.divider()

# 6. BẢNG ĐIỂM
st.subheader("1. Bảng điểm sinh viên")

bang = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
\})

st.dataframe(bang, use_container_width=True)

# 7. THỐNG KÊ
st.subheader("2. Thống kê kết quả")

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Điểm trung bình", round(diem_tb, 2))
c2.metric("Điểm cao nhất", sv_max["Tong_ket"])
c3.metric("Điểm thấp nhất", sv_min["Tong_ket"])
c4.metric("Số sinh viên đạt", so_sv_dat)

st.write("Sinh viên cao nhất:", sv_max["Ho_ten"])
st.write("Sinh viên thấp nhất:", sv_min["Ho_ten"])

st.divider()

# 8. TRA CỨU SINH VIÊN
st.subheader("3. Tra cứu điểm sinh viên")

ten = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten].iloc[0]

st.write("Thông tin sinh viên:", ten)

c1, c2, c3 = st.columns(3)

c1.metric("Chuyên cần", sv["Chuyen_can"])
c2.metric("Giữa kỳ", sv["Giua_ky"])
c3.metric("Cuối kỳ", sv["Cuoi_ky"])

st.metric("Điểm tổng kết", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

st.divider()

# 9. BIỂU ĐỒ
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(
    df["Ho_ten"],
    df["Tong_ket"],
    color="skyblue"
)

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)

fig.tight_layout()
st.pyplot(fig)

# 10. THÔNG TIN NGƯỜI TẠO
st.divider()

st.caption("Người tạo: PHẠM THỊ THANH MAI")
st.caption("MSSV: 051308012871")
