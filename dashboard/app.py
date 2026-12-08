import io
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Dasbor Kedai Hitam Putih",
    layout="wide",
    initial_sidebar_state="expanded",
)

KARYAWAN_LIST = [
    "Raka Pratama",
    "Sari Lestari",
    "Dimas Anggara",
    "Nia Kurniasih",
    "Bayu Setiawan",
]

REQUIRED_PRESENSI_COLS = {
    "tanggal", "bulan", "karyawan", "status", "menit_telat",
    "potongan_harian", "denda", "penalti"
}
REQUIRED_GAJI_COLS = {
    "employee_name", "month", "late_fines", "absence_deductions",
    "absence_penalties", "kasbon_x", "total_deductions", "net_salary"
}
REQUIRED_PENGAJUAN_COLS = {"karyawan", "tanggal", "status"}


@st.cache_data
def build_sample_data():
    sample_presensi = pd.DataFrame([
        # 2026-10 (pekan 40-44)
        {"tanggal": "2026-10-02", "bulan": "2026-10", "pekan": 40, "shift": "Pagi", "karyawan": "Raka Pratama", "status": "hadir", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
        {"tanggal": "2026-10-05", "bulan": "2026-10", "pekan": 41, "shift": "Malam", "karyawan": "Sari Lestari", "status": "terlambat", "menit_telat": 35, "potongan_harian": 0, "denda": 10000, "penalti": 0},
        {"tanggal": "2026-10-08", "bulan": "2026-10", "pekan": 41, "shift": "Pagi", "karyawan": "Dimas Anggara", "status": "terlambat", "menit_telat": 25, "potongan_harian": 0, "denda": 5000, "penalti": 0},
        {"tanggal": "2026-10-12", "bulan": "2026-10", "pekan": 42, "shift": "Malam", "karyawan": "Raka Pratama", "status": "alpa", "menit_telat": 0, "potongan_harian": 120000, "denda": 0, "penalti": 25000},
        {"tanggal": "2026-10-15", "bulan": "2026-10", "pekan": 42, "shift": "Pagi", "karyawan": "Nia Kurniasih", "status": "izin", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
        {"tanggal": "2026-10-18", "bulan": "2026-10", "pekan": 42, "shift": "Malam", "karyawan": "Bayu Setiawan", "status": "sakit", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
        {"tanggal": "2026-10-22", "bulan": "2026-10", "pekan": 43, "shift": "Pagi", "karyawan": "Bayu Setiawan", "status": "izin_ditolak", "menit_telat": 0, "potongan_harian": 120000, "denda": 0, "penalti": 25000},
        {"tanggal": "2026-10-29", "bulan": "2026-10", "pekan": 44, "shift": "Pagi", "karyawan": "Dimas Anggara", "status": "hadir", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
        # 2026-11 (pekan 45-49)
        {"tanggal": "2026-11-03", "bulan": "2026-11", "pekan": 45, "shift": "Pagi", "karyawan": "Raka Pratama", "status": "hadir", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
        {"tanggal": "2026-11-06", "bulan": "2026-11", "pekan": 45, "shift": "Malam", "karyawan": "Sari Lestari", "status": "terlambat", "menit_telat": 30, "potongan_harian": 0, "denda": 10000, "penalti": 0},
        {"tanggal": "2026-11-10", "bulan": "2026-11", "pekan": 46, "shift": "Pagi", "karyawan": "Dimas Anggara", "status": "hadir", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
        {"tanggal": "2026-11-14", "bulan": "2026-11", "pekan": 46, "shift": "Malam", "karyawan": "Nia Kurniasih", "status": "izin", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
        {"tanggal": "2026-11-20", "bulan": "2026-11", "pekan": 47, "shift": "Pagi", "karyawan": "Raka Pratama", "status": "izin_ditolak", "menit_telat": 0, "potongan_harian": 120000, "denda": 0, "penalti": 25000},
        {"tanggal": "2026-11-24", "bulan": "2026-11", "pekan": 48, "shift": "Malam", "karyawan": "Bayu Setiawan", "status": "sakit", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
        {"tanggal": "2026-11-30", "bulan": "2026-11", "pekan": 49, "shift": "Pagi", "karyawan": "Sari Lestari", "status": "hadir", "menit_telat": 0, "potongan_harian": 0, "denda": 0, "penalti": 0},
    ])

    sample_gaji = pd.DataFrame([
        {"employee_name": "Raka Pratama", "month": "2026-10", "late_fines": 25000, "absence_deductions": 240000, "absence_penalties": 50000, "kasbon_x": 0, "total_deductions": 315000, "net_salary": 2925000},
        {"employee_name": "Sari Lestari", "month": "2026-10", "late_fines": 285000, "absence_deductions": 110000, "absence_penalties": 25000, "kasbon_x": 0, "total_deductions": 420000, "net_salary": 2550000},
        {"employee_name": "Dimas Anggara", "month": "2026-10", "late_fines": 140000, "absence_deductions": 130000, "absence_penalties": 25000, "kasbon_x": 200000, "total_deductions": 495000, "net_salary": 3015000},
        {"employee_name": "Nia Kurniasih", "month": "2026-10", "late_fines": 0, "absence_deductions": 115000, "absence_penalties": 25000, "kasbon_x": 350000, "total_deductions": 490000, "net_salary": 2615000},
        {"employee_name": "Bayu Setiawan", "month": "2026-10", "late_fines": 125000, "absence_deductions": 625000, "absence_penalties": 125000, "kasbon_x": 100000, "total_deductions": 975000, "net_salary": 2400000},
        {"employee_name": "Raka Pratama", "month": "2026-11", "late_fines": 20000, "absence_deductions": 120000, "absence_penalties": 25000, "kasbon_x": 200000, "total_deductions": 365000, "net_salary": 2635000},
        {"employee_name": "Sari Lestari", "month": "2026-11", "late_fines": 30000, "absence_deductions": 220000, "absence_penalties": 50000, "kasbon_x": 350000, "total_deductions": 650000, "net_salary": 2100000},
        {"employee_name": "Dimas Anggara", "month": "2026-11", "late_fines": 30000, "absence_deductions": 0, "absence_penalties": 0, "kasbon_x": 0, "total_deductions": 30000, "net_salary": 3220000},
        {"employee_name": "Nia Kurniasih", "month": "2026-11", "late_fines": 140000, "absence_deductions": 230000, "absence_penalties": 50000, "kasbon_x": 0, "total_deductions": 420000, "net_salary": 2455000},
        {"employee_name": "Bayu Setiawan", "month": "2026-11", "late_fines": 20000, "absence_deductions": 250000, "absence_penalties": 50000, "kasbon_x": 0, "total_deductions": 320000, "net_salary": 2805000},
    ])
    return sample_presensi, sample_gaji


@st.cache_data
def normalize_presensi(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if "bulan" not in out.columns and "tanggal" in out.columns:
        out["bulan"] = pd.to_datetime(out["tanggal"], errors="coerce").dt.strftime("%Y-%m")
    if "pekan" in out.columns:
        out["pekan"] = pd.to_numeric(out["pekan"], errors="coerce").astype("Int64")
    elif "tanggal" in out.columns:
        out["pekan"] = pd.to_datetime(out["tanggal"], errors="coerce").dt.isocalendar().week.astype("Int64")

    if "status" in out.columns:
        out["status"] = out["status"].astype(str).str.strip().str.lower()

    for col in ["menit_telat", "potongan_harian", "denda", "penalti"]:
        if col in out.columns:
            out[col] = pd.to_numeric(out[col], errors="coerce").fillna(0)
        else:
            out[col] = 0.0
    return out


def validate_and_read_csv(uploaded_file, required_cols: set, label: str):
    if uploaded_file is None:
        return None, None
    if not uploaded_file.name.lower().endswith(".csv"):
        return None, f"Berkas {label} ditolak: format berkas harus berakhiran .csv."
    try:
        raw_bytes = uploaded_file.getvalue()
        df_up = pd.read_csv(io.BytesIO(raw_bytes))
    except Exception:
        return None, f"Berkas {label} ditolak: isi CSV tidak dapat dibaca atau format kolom/delimiter tidak valid."

    if df_up.empty:
        return None, f"Berkas {label} ditolak: berkas CSV kosong (tidak ada baris data)."

    missing_cols = sorted(required_cols - set(df_up.columns))
    if missing_cols:
        return None, f"Berkas {label} ditolak: kolom wajib tidak lengkap -> {', '.join(missing_cols)}."

    return df_up, None


def format_rp(val: float) -> str:
    return f"Rp{int(round(val)):,}".replace(",", ".")


df_presensi, df_gaji = build_sample_data()
df_presensi = normalize_presensi(df_presensi)
using_sample = True

st.title("Dasbor Presensi & Penggajian — Kedai Hitam Putih")
st.caption("Monitoring kehadiran, keterlambatan, potongan, dan kasbon karyawan secara interaktif.")

with st.sidebar:
    st.header("Unggah Data CSV Ekspor")
    st.caption("Format berkas: presensi_YYYY-MM.csv, pengajuan_YYYY-MM.csv, gaji_YYYY-MM.csv")
    up_presensi = st.file_uploader("presensi_YYYY-MM.csv", type=["csv"])
    up_pengajuan = st.file_uploader("pengajuan_YYYY-MM.csv", type=["csv"])
    up_gaji = st.file_uploader("gaji_YYYY-MM.csv", type=["csv"])

if up_presensi is not None:
    df_p_val, err_p = validate_and_read_csv(up_presensi, REQUIRED_PRESENSI_COLS, "presensi")
    if err_p:
        st.error(err_p)
    else:
        df_presensi = normalize_presensi(df_p_val)
        using_sample = False

if up_pengajuan is not None:
    df_aj_val, err_aj = validate_and_read_csv(up_pengajuan, REQUIRED_PENGAJUAN_COLS, "pengajuan")
    if err_aj:
        st.error(err_aj)
    else:
        st.success(f"Berkas pengajuan valid ({len(df_aj_val)} baris).")

if up_gaji is not None:
    df_g_val, err_g = validate_and_read_csv(up_gaji, REQUIRED_GAJI_COLS, "gaji")
    if err_g:
        st.error(err_g)
    else:
        df_gaji = df_g_val.copy()
        for col in ["late_fines", "absence_deductions", "absence_penalties", "kasbon_x", "total_deductions", "net_salary"]:
            df_gaji[col] = pd.to_numeric(df_gaji[col], errors="coerce").fillna(0)
        using_sample = False

if using_sample:
    st.warning("DATA CONTOH — Tampilan ini menggunakan data contoh awal.")
else:
    st.success("DATA TERBARU — Menggunakan berkas CSV yang telah diunggah dan tervalidasi.")

bulan_tersedia = sorted(df_presensi["bulan"].dropna().unique().tolist())
karyawan_tersedia = sorted(
    set(df_presensi["karyawan"].dropna().unique().tolist()) | set(KARYAWAN_LIST)
)

col_f1, col_f2 = st.columns(2)
with col_f1:
    pilihan_bulan = st.selectbox("Filter Bulan", options=bulan_tersedia if bulan_tersedia else ["-"])
with col_f2:
    pilihan_karyawan = st.multiselect(
        "Filter Karyawan",
        options=karyawan_tersedia,
        default=[],
        placeholder="Semua karyawan"
    )

df_p_filt = df_presensi.copy()
df_g_filt = df_gaji.copy()

if pilihan_bulan and pilihan_bulan != "-":
    df_p_filt = df_p_filt[df_p_filt["bulan"] == pilihan_bulan]
    df_g_filt = df_g_filt[df_g_filt["month"] == pilihan_bulan]

if pilihan_karyawan:
    df_p_filt = df_p_filt[df_p_filt["karyawan"].isin(pilihan_karyawan)]
    df_g_filt = df_g_filt[df_g_filt["employee_name"].isin(pilihan_karyawan)]

st.divider()

if df_p_filt.empty:
    st.info("Tidak ada data presensi untuk kombinasi filter bulan dan karyawan yang dipilih.")
else:
    jml_hadir = int((df_p_filt["status"] == "hadir").sum())
    jml_terlambat = int((df_p_filt["status"] == "terlambat").sum())
    jml_izin_sakit = int(df_p_filt["status"].isin(["izin", "sakit"]).sum())
    jml_alpa = int(df_p_filt["status"].isin(["alpa", "izin_ditolak"]).sum())

    if not df_g_filt.empty:
        total_potongan = float(df_g_filt["total_deductions"].sum())
        total_kasbon = float(df_g_filt["kasbon_x"].sum())
    else:
        total_potongan = float((df_p_filt["potongan_harian"] + df_p_filt["denda"] + df_p_filt["penalti"]).sum())
        total_kasbon = 0.0

    k1, k2, k3, k4, k5, k6 = st.columns(6)
    k1.metric("Hadir", jml_hadir)
    k2.metric("Terlambat", jml_terlambat)
    k3.metric("Izin/Sakit", jml_izin_sakit)
    k4.metric("Alpa", jml_alpa)
    k5.metric("Total Potongan", format_rp(total_potongan))
    k6.metric("Total Kasbon", format_rp(total_kasbon))

    st.divider()

    g1, g2 = st.columns(2)

    with g1:
        st.subheader("Keterlambatan Antar Karyawan")
        telat_per_emp = (
            df_p_filt[df_p_filt["status"] == "terlambat"]
            .groupby("karyawan", as_index=False)
            .agg(
                total_menit_telat=("menit_telat", "sum"),
                frekuensi_telat=("status", "count"),
            )
            .sort_values("total_menit_telat", ascending=False)
        )
        if telat_per_emp.empty:
            st.info("Tidak ada catatan keterlambatan pada filter yang dipilih.")
        else:
            fig_telat = px.bar(
                telat_per_emp,
                x="karyawan",
                y="total_menit_telat",
                hover_data=["frekuensi_telat"],
                labels={
                    "karyawan": "Karyawan",
                    "total_menit_telat": "Total Menit Telat",
                    "frekuensi_telat": "Frekuensi Telat",
                },
                title="Akumulasi Menit Terlambat per Karyawan",
            )
            fig_telat.update_layout(margin=dict(t=40, b=20, l=10, r=10), height=340)
            st.plotly_chart(fig_telat, use_container_width=True)

    with g2:
        st.subheader("Tren Kehadiran Mingguan")
        tren_mingguan = (
            df_p_filt[df_p_filt["status"] == "hadir"]
            .dropna(subset=["pekan"])
            .groupby("pekan", as_index=False)["status"]
            .count()
            .rename(columns={"status": "jumlah_hadir"})
            .sort_values("pekan")
        )
        if tren_mingguan.empty:
            st.info("Tidak ada data kehadiran mingguan pada filter yang dipilih.")
        else:
            tren_mingguan["pekan_label"] = "Pekan " + tren_mingguan["pekan"].astype(int).astype(str)
            fig_tren = px.line(
                tren_mingguan,
                x="pekan_label",
                y="jumlah_hadir",
                markers=True,
                labels={
                    "pekan_label": "Pekan",
                    "jumlah_hadir": "Jumlah Hadir",
                },
                title="Jumlah Kehadiran per Pekan",
            )
            fig_tren.update_layout(margin=dict(t=40, b=20, l=10, r=10), height=340)
            st.plotly_chart(fig_tren, use_container_width=True)

st.divider()
st.subheader("Ringkasan Kasbon per Karyawan")
if df_g_filt.empty:
    st.info("Data kasbon/gaji belum tersedia untuk filter yang dipilih.")
else:
    kasbon_emp = (
        df_g_filt.groupby("employee_name", as_index=False)["kasbon_x"]
        .sum()
        .rename(columns={"employee_name": "Karyawan", "kasbon_x": "Total Kasbon"})
        .sort_values("Total Kasbon", ascending=False)
    )
    kasbon_emp["Total Kasbon (Rp)"] = kasbon_emp["Total Kasbon"].apply(format_rp)
    st.dataframe(
        kasbon_emp[["Karyawan", "Total Kasbon (Rp)"]],
        width="stretch",
        hide_index=True,
    )
