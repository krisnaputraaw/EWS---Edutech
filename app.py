import streamlit as st
import pandas as pd
import joblib
from datetime import datetime

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EWS - Universitas Edutech",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── GLOBAL CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ── Reset & Base ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    font-size: 14px;
}

/* Remove default Streamlit header/footer chrome */
header { visibility: hidden; height: 0 !important; }
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }

/* Page background */
.main { background-color: #F8FAFC !important; }

/* Main content padding */
.main .block-container {
    max-width: 1200px !important;
    padding-top: 0 !important;
    padding-left: 1.5rem !important;
    padding-right: 1.5rem !important;
    padding-bottom: 2rem !important;
}

/* ── TOPBAR ── */
.ews-topbar {
    background: #0F172A;
    padding: 16px 24px;
    display: flex;
    align-items: center;
    gap: 16px;
    border-bottom: 1px solid rgba(255,255,255,0.06);
    margin: 0 -1.5rem 24px -1.5rem;
}
.ews-logo-text strong {
    display: block;
    color: #FFFFFF;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.07em;
    line-height: 1.2;
}
.ews-logo-text span {
    color: #94A3B8;
    font-size: 10px;
    font-weight: 400;
    letter-spacing: 0.04em;
}
.ews-topbar-sep { width: 1px; height: 26px; background: rgba(255,255,255,0.12); }
.ews-topbar-title { color: #FFFFFF; font-size: 15px; font-weight: 600; letter-spacing: -0.01em; }

/* ── SIDEBAR ── */
section[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 0.5px solid rgba(0,0,0,0.08) !important;
    min-width: 240px !important;
    max-width: 240px !important;
}
section[data-testid="stSidebar"] > div { padding-top: 2rem !important; }

.nav-section-label {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #94A3B8;
    text-transform: uppercase;
    padding: 18px 14px 8px;
}
.nav-item {
    display: flex;
    align-items: center;
    padding: 9px 12px;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 500;
    color: #64748B;
    margin: 1px 8px;
    cursor: pointer;
    transition: all 0.15s;
}
.nav-item:hover { background: #F1F5F9; color: #0F172A; }
.nav-item.active {
    background: #EFF6FF;
    color: #1D4ED8;
    font-weight: 600;
    border-left: 2.5px solid #1D4ED8;
    border-radius: 0 8px 8px 0;
    padding-left: 10px;
    margin-left: 0;
}

/* ── PAGE BODY ── */
.ews-body {
    padding: 24px 28px;
}

/* ── SECTION LABEL ── */
.ews-section-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #94A3B8;
    text-transform: uppercase;
    margin: 0 0 14px 0;
}

/* ── CARDS ── */
.ews-card {
    background: #FFFFFF;
    border: 0.5px solid rgba(0,0,0,0.08);
    border-radius: 12px;
    padding: 18px 20px;
    margin-bottom: 12px;
}
.ews-card-header {
    font-size: 12px;
    font-weight: 700;
    color: #0F172A;
    letter-spacing: 0.02em;
    padding-bottom: 13px;
    border-bottom: 0.5px solid rgba(0,0,0,0.07);
    margin-bottom: 16px;
}

/* ── FIELD LABELS ── */
.ews-field-label {
    font-size: 12px;
    font-weight: 500;
    color: #64748B;
    margin: 0 0 5px 0;
    display: block;
    line-height: 1.3;
}
.ews-field-row {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 12px;
}
.ews-field-row .ews-field-label {
    margin: 0;
    flex: 1;
}

/* Hide Streamlit widget labels (we use our own) */
div[data-testid="stNumberInput"] label,
div[data-testid="stSelectbox"] label {
    display: none !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}

/* ── INPUT STYLING ── */
div[data-testid="stNumberInput"],
div[data-testid="stSelectbox"] {
    margin: 0 !important;
}
div[data-testid="stNumberInput"] > div,
div[data-testid="stSelectbox"] > div {
    margin-top: 0 !important;
}

div[data-testid="stNumberInput"] input {
    height: 36px !important;
    min-height: 36px !important;
    font-size: 13px !important;
    border: 0.5px solid rgba(0,0,0,0.15) !important;
    border-radius: 8px !important;
    padding: 0 12px !important;
    background: #FFFFFF !important;
    color: #0F172A !important;
    transition: border-color 0.15s, box-shadow 0.15s !important;
}
div[data-testid="stNumberInput"] input:focus {
    border-color: #3B82F6 !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.1) !important;
    outline: none !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    height: 36px !important;
    min-height: 36px !important;
    font-size: 13px !important;
    border: 0.5px solid rgba(0,0,0,0.15) !important;
    border-radius: 8px !important;
    background: #FFFFFF !important;
    color: #0F172A !important;
}

/* ── FORM ── */
form[data-testid="stForm"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    box-shadow: none !important;
}

/* ── BUTTONS ── */
/* Submit / primary */
div.stFormSubmitButton > button {
    background: #0F172A !important;
    color: #FFFFFF !important;
    border: none !important;
    height: 42px !important;
    padding: 0 24px !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    letter-spacing: 0.05em !important;
    border-radius: 8px !important;
    width: 100% !important;
    margin-top: 4px !important;
    transition: background 0.15s, transform 0.1s !important;
    cursor: pointer !important;
}
div.stFormSubmitButton > button:hover {
    background: #1E293B !important;
    transform: translateY(-1px) !important;
    color: #FFFFFF !important;
}

/* Secondary outline buttons */
div.stButton > button {
    background: #FFFFFF !important;
    color: #0F172A !important;
    border: 0.5px solid rgba(0,0,0,0.18) !important;
    height: 36px !important;
    padding: 0 16px !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    width: 100% !important;
    margin: 0 !important;
    transition: all 0.15s !important;
}
div.stButton > button:hover {
    background: #F8FAFC !important;
    border-color: rgba(0,0,0,0.3) !important;
    transform: translateX(2px) !important;
}

/* Reset button variant */
div.ews-reset-btn > div.stButton > button {
    width: auto !important;
    height: 32px !important;
    font-size: 12px !important;
    font-weight: 500 !important;
    color: #64748B !important;
    border-color: rgba(0,0,0,0.12) !important;
    padding: 0 14px !important;
}
div.ews-reset-btn > div.stButton > button:hover {
    color: #0F172A !important;
    transform: none !important;
}

/* Primary admin button */
div.ews-primary-btn > div.stButton > button {
    background: #0F172A !important;
    color: #FFFFFF !important;
    border: none !important;
    height: 38px !important;
}
div.ews-primary-btn > div.stButton > button:hover {
    background: #1E293B !important;
    transform: none !important;
}

/* Remove gap between stButton elements */
div[data-testid="stVerticalBlockBorderWrapper"] div[data-testid="element-container"]:has(div.stButton) {
    margin: 0 !important;
    padding: 0 !important;
}

/* ── RESULT COMPONENTS ── */
.ews-status-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
.ews-badge-safe  { background: #DCFCE7; color: #15803D; }
.ews-badge-warn  { background: #FEF3C7; color: #B45309; }
.ews-badge-danger { background: #FEE2E2; color: #DC2626; }

.ews-risk-label {
    text-align: center;
    font-size: 12px;
    color: #64748B;
    margin-top: 6px;
}
.ews-risk-label strong { color: #0F172A; font-weight: 600; }

.ews-insight-pill {
    display: inline-block;
    background: #EFF6FF;
    color: #1D4ED8;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.06em;
    padding: 3px 8px;
    border-radius: 4px;
    text-transform: uppercase;
    margin-bottom: 8px;
}
.ews-insight-text {
    font-size: 12px;
    color: #64748B;
    line-height: 1.55;
}

.ews-rec-card {
    border-left: 2.5px solid #CBD5E1;
    background: #F8FAFC;
    border-radius: 0 8px 8px 0;
    padding: 10px 14px;
    margin-bottom: 8px;
}
.ews-rec-card:last-child { margin-bottom: 0; }
.ews-rec-title { font-size: 13px; font-weight: 600; color: #0F172A; margin-bottom: 3px; }
.ews-rec-desc  { font-size: 12px; color: #64748B; line-height: 1.45; }

.ews-timestamp {
    text-align: right;
    font-size: 11px;
    color: #94A3B8;
    margin-top: 8px;
}

.ews-admin-header {
    font-size: 12px;
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 12px;
}

.ews-empty-state {
    padding: 40px 20px;
    text-align: center;
}
.ews-empty-title { font-size: 14px; font-weight: 600; color: #0F172A; margin-bottom: 6px; }
.ews-empty-desc  { font-size: 12px; color: #94A3B8; line-height: 1.5; max-width: 240px; margin: 0 auto; }

/* ── INLINE FIELD ROW (label kiri, input kanan) ── */
.ews-inline-field {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 10px;
}
.ews-inline-field .ews-field-label {
    margin: 0;
    flex: 1;
    white-space: nowrap;
}
.ews-inline-field .ews-input-col {
    flex: 0 0 140px;
}

/* ── Global reset: stVerticalBlockBorderWrapper (must come first) ── */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border: none !important;
    padding: 0 !important;
    box-shadow: none !important;
    background: transparent !important;
    margin: 0 !important;
}

/* Tighten vertical gaps globally */
div[data-testid="stVerticalBlock"] { gap: 0 !important; }
div[data-testid="element-container"] { margin: 0 !important; padding: 0 !important; }

/* ── st.container(border=True) inside form → card styling (after reset, wins by cascade) ── */
div[data-testid="stForm"] div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF !important;
    border: 0.5px solid rgba(0,0,0,0.10) !important;
    border-radius: 12px !important;
    padding: 18px 20px !important;
    margin-bottom: 12px !important;
    box-shadow: none !important;
}
div[data-testid="stForm"] div[data-testid="stVerticalBlockBorderWrapper"] div[data-testid="stVerticalBlock"] {
    gap: 6px !important;
}

/* Divider */
hr { border-color: rgba(0,0,0,0.06) !important; margin: 0.75rem 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── SESSION STATE ──────────────────────────────────────────────────────────────
if "prediction_results" not in st.session_state:
    st.session_state.prediction_results = None

# ── LOAD MODEL ────────────────────────────────────────────────────────────────
@st.cache_resource
def load_models():
    model = joblib.load("model/rf_model.joblib")
    preprocessor = joblib.load("model/preprocessor.joblib")
    return model, preprocessor

try:
    model, preprocessor = load_models()
except Exception as e:
    st.error(f"Gagal memuat model AI. Pastikan folder 'model/' berisi file .joblib yang sesuai. ({e})")
    st.stop()

# ── TOPBAR ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="ews-topbar">
    <div class="ews-logo-text">
        <strong>UNIVERSITAS EDUTECH</strong>
        <span>Academic Quality Unit</span>
    </div>
    <div class="ews-topbar-sep"></div>
    <div class="ews-topbar-title">Early Warning System Dropout Prediction</div>
</div>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("""
    <div class="nav-section-label">Menu</div>
    <div class="nav-item">Overview</div>
    <div class="nav-item">Student Data</div>
    <div class="nav-item active">Predictive Analytics</div>
    <div class="nav-item">Reports</div>
    <div class="nav-item">Settings</div>
    """, unsafe_allow_html=True)

# HELPERS
def draw_gauge(graduate_pct: int, color: str) -> str:
    """SVG semicircle gauge."""
    import math
    r, cx, cy = 44, 70, 64
    filled = (graduate_pct / 100.0) * math.pi * r

    def pt(angle):
        return cx + r * math.cos(angle), cy + r * math.sin(angle)

    sx, sy = pt(math.pi)
    ex, ey = pt(2 * math.pi)
    fx, fy = pt(math.pi + (graduate_pct / 100.0) * math.pi)

    return f"""
    <div style="text-align:center; padding: 6px 0 4px;">
        <svg width="150" height="82" viewBox="0 0 140 74"
             role="img" aria-label="Gauge: {graduate_pct}% kemungkinan lulus"
             xmlns="http://www.w3.org/2000/svg">
            <path d="M {sx:.2f} {sy:.2f} A {r} {r} 0 0 1 {ex:.2f} {ey:.2f}"
                  fill="none" stroke="#E2E8F0" stroke-width="9" stroke-linecap="round"/>
            <path d="M {sx:.2f} {sy:.2f} A {r} {r} 0 0 1 {fx:.2f} {fy:.2f}"
                  fill="none" stroke="{color}" stroke-width="9" stroke-linecap="round"/>
            <text x="70" y="56" text-anchor="middle"
                  font-family="Inter,sans-serif" font-weight="700" font-size="17"
                  fill="#0F172A">{graduate_pct}%</text>
            <text x="70" y="66" text-anchor="middle"
                  font-family="Inter,sans-serif" font-size="6.5" fill="#64748B"
                  font-weight="500">Peluang kelulusan</text>
        </svg>
    </div>"""


def risk_meta(dropout_pct: int) -> dict:
    if dropout_pct >= 60:
        return dict(
            color="#DC2626", badge_class="ews-badge-danger", label="Risiko tinggi",
            accent="#DC2626",
            insight="Faktor utama: rasio SKS lulus rendah dan terdapat indikator finansial bermasalah. Intervensi segera diperlukan.",
            recs=[
                ("Konseling akademik wajib",
                 "Jadwalkan sesi bimbingan tatap muka wajib dengan penasihat akademik dalam 7 hari ke depan."),
                ("Restrukturisasi SPP",
                 "Koordinasikan dengan bagian keuangan untuk program cicilan biaya tertunggak."),
            ],
        )
    if dropout_pct >= 30:
        return dict(
            color="#D97706", badge_class="ews-badge-warn", label="Risiko sedang",
            accent="#D97706",
            insight="Faktor utama: performa akademik di bawah rata-rata dengan catatan finansial yang perlu dipantau secara berkala.",
            recs=[
                ("Surat peringatan dini",
                 "Kirimkan notifikasi perhatian akademik resmi melalui email penasihat akademik."),
                ("Program pengayaan",
                 "Undang mahasiswa mengikuti pendampingan belajar tambahan bersama asisten dosen."),
            ],
        )
    return dict(
        color="#16A34A", badge_class="ews-badge-safe", label="Status aman",
        accent="#16A34A",
        insight="Performa akademik solid dengan pembayaran SPP lancar. Tidak ada indikator risiko yang terdeteksi.",
        recs=[
            ("Apresiasi kemajuan belajar",
             "Sampaikan pesan apresiasi atas performa memuaskan yang telah dicapai mahasiswa."),
            ("Pengembangan ekstra",
             "Dorong partisipasi aktif dalam organisasi, kepanitiaan, atau lomba akademik."),
        ],
    )

# ── MAIN LAYOUT ───────────────────────────────────────────────────────────────
col_left, col_right = st.columns([3, 2], gap="large")

# ══════════════════════════════════════════════════════════════════════════════
# LEFT COLUMN — INPUT FORM
# ══════════════════════════════════════════════════════════════════════════════
with col_left:
    st.markdown("<div class='ews-section-label'>Input data mahasiswa</div>", unsafe_allow_html=True)

    with st.form("ews_form"):

        # ── Card 1: Demografi & Finansial ────────────────────────────────────
        with st.container(border=True):
            st.markdown("<div class='ews-card-header'>Profil demografi &amp; finansial</div>",
                        unsafe_allow_html=True)

            # Row: Umur
            lc, rc = st.columns([3, 2])
            with lc:
                st.markdown("<span class='ews-field-label'>Umur saat pendaftaran (tahun)</span>",
                            unsafe_allow_html=True)
            with rc:
                age = st.number_input("age", min_value=15, max_value=80, value=20, step=1,
                                      label_visibility="collapsed")

            # Row: Tunggakan finansial
            lc, rc = st.columns([3, 2])
            with lc:
                st.markdown("<span class='ews-field-label'>Tunggakan finansial</span>",
                            unsafe_allow_html=True)
            with rc:
                debtor = st.selectbox("debtor", options=[0, 1],
                                      format_func=lambda x: "Tidak ada" if x == 0 else "Ada tunggakan",
                                      label_visibility="collapsed")

            # Row: Status SPP
            lc, rc = st.columns([3, 2])
            with lc:
                st.markdown("<span class='ews-field-label'>Status SPP</span>",
                            unsafe_allow_html=True)
            with rc:
                tuition = st.selectbox("tuition", options=[1, 0],
                                       format_func=lambda x: "Lunas" if x == 1 else "Belum lunas",
                                       label_visibility="collapsed")

            # Row: Penerima beasiswa
            lc, rc = st.columns([3, 2])
            with lc:
                st.markdown("<span class='ews-field-label'>Penerima beasiswa</span>",
                            unsafe_allow_html=True)
            with rc:
                scholarship = st.selectbox("scholarship", options=[0, 1],
                                           format_func=lambda x: "Tidak" if x == 0 else "Ya",
                                           label_visibility="collapsed")

        # ── Card 2: Akademik Semester 1 ──────────────────────────────────────
        with st.container(border=True):
            st.markdown("<div class='ews-card-header'>Rekam jejak akademik semester 1</div>",
                        unsafe_allow_html=True)

            # Row: Nilai rata-rata
            lc, rc = st.columns([3, 2])
            with lc:
                st.markdown("<span class='ews-field-label'>Nilai rata-rata (0–20)</span>",
                            unsafe_allow_html=True)
            with rc:
                sem1_grade = st.number_input("grade", min_value=0.0, max_value=20.0, value=12.0, step=0.1,
                                             label_visibility="collapsed")

            # Row: SKS lulus
            lc, rc = st.columns([3, 2])
            with lc:
                st.markdown("<span class='ews-field-label'>SKS lulus</span>",
                            unsafe_allow_html=True)
            with rc:
                sem1_approved = st.number_input("approved", min_value=0, max_value=30, value=6, step=1,
                                                label_visibility="collapsed")

            # Row: SKS diambil
            lc, rc = st.columns([3, 2])
            with lc:
                st.markdown("<span class='ews-field-label'>SKS diambil</span>",
                            unsafe_allow_html=True)
            with rc:
                sem1_enrolled = st.number_input("enrolled", min_value=1, max_value=30, value=6, step=1,
                                                label_visibility="collapsed")

            # Row: Nilai masuk
            lc, rc = st.columns([3, 2])
            with lc:
                st.markdown("<span class='ews-field-label'>Nilai masuk</span>",
                            unsafe_allow_html=True)
            with rc:
                admission_grade = st.number_input("adm_grade", min_value=0.0, max_value=200.0, value=120.0, step=1.0,
                                                  label_visibility="collapsed")

        submitted = st.form_submit_button(
            "JALANKAN ANALISIS PREDIKSI",
            type="primary",
            use_container_width=True,
        )

# ── PREDICTION LOGIC ──────────────────────────────────────────────────────────
if submitted:
    defaults = dict(
        Marital_status=1, Application_mode=1, Application_order=1, Course=9500,
        Daytime_evening_attendance=1, Previous_qualification=1,
        Previous_qualification_grade=130.0, Nacionality=1,
        Mothers_qualification=1, Fathers_qualification=1,
        Mothers_occupation=1, Fathers_occupation=1,
        Displaced=1, Educational_special_needs=0, Gender=0, International=0,
        Curricular_units_1st_sem_credited=0, Curricular_units_1st_sem_evaluations=6,
        Curricular_units_1st_sem_without_evaluations=0,
        Unemployment_rate=10.8, Inflation_rate=1.4, GDP=1.7,
    )
    defaults.update({
        "Age_at_enrollment": age,
        "Debtor": debtor,
        "Tuition_fees_up_to_date": tuition,
        "Scholarship_holder": scholarship,
        "Curricular_units_1st_sem_approved": sem1_approved,
        "Curricular_units_1st_sem_enrolled": sem1_enrolled,
        "Curricular_units_1st_sem_grade": sem1_grade,
        "Admission_grade": admission_grade,
    })

    with st.spinner("Memproses analisis..."):
        try:
            df = pd.DataFrame([defaults])
            prep = preprocessor.transform(df)
            pred = model.predict(prep)[0]
            proba = model.predict_proba(prep)[0]
            st.session_state.prediction_results = {
                "prediction": int(pred),
                "prob_dropout": float(proba[0]),
                "prob_graduate": float(proba[1]),
                "timestamp": datetime.now().strftime("%d %B %Y — %H:%M"),
            }
        except Exception as e:
            st.error(f"Kegagalan pengolahan data: {e}")

# ══════════════════════════════════════════════════════════════════════════════
# RIGHT COLUMN — RESULTS
# ══════════════════════════════════════════════════════════════════════════════
with col_right:
    hdr_l, hdr_r = st.columns([3, 1], vertical_alignment="center")
    with hdr_l:
        st.markdown("<div class='ews-section-label'>Hasil evaluasi risiko &amp; rekomendasi</div>",
                    unsafe_allow_html=True)
    with hdr_r:
        st.markdown('<div class="ews-reset-btn" style="text-align:right;">', unsafe_allow_html=True)
        if st.button("Reset", key="btn_reset"):
            st.session_state.prediction_results = None
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:4px;'></div>", unsafe_allow_html=True)

    # ── RESULTS ──────────────────────────────────────────────────────────────
    if st.session_state.prediction_results:
        res = st.session_state.prediction_results
        dropout_pct  = int(res["prob_dropout"]  * 100)
        graduate_pct = int(res["prob_graduate"] * 100)
        meta = risk_meta(dropout_pct)

        # Row 1: Gauge + Insight
        rc1, rc2 = st.columns(2, gap="small")

        with rc1:
            st.markdown(f"""
            <div class="ews-card" style="text-align:center;">
                {draw_gauge(graduate_pct, meta['color'])}
                <div style="display:flex; justify-content:center; margin:6px 0 4px;">
                    <span class="ews-status-badge {meta['badge_class']}">{meta['label']}</span>
                </div>
                <div class="ews-risk-label">Risiko dropout: <strong>{dropout_pct}%</strong></div>
            </div>
            """, unsafe_allow_html=True)

        with rc2:
            st.markdown(f"""
            <div class="ews-card" style="height:100%; min-height:150px;">
                <span class="ews-insight-pill">Wawasan Model</span>
                <p class="ews-insight-text">{meta['insight']}</p>
            </div>
            """, unsafe_allow_html=True)

        # Row 2: Rekomendasi
        recs_html = "".join(
            f"""<div class="ews-rec-card" style="border-left-color:{meta['accent']};">
                    <div class="ews-rec-title">{t}</div>
                    <div class="ews-rec-desc">{d}</div>
               </div>"""
            for t, d in meta["recs"]
        )
        st.markdown(f"""
        <div class="ews-card">
            <div class="ews-card-header">
                Rekomendasi tindakan
            </div>
            {recs_html}
            <div class="ews-timestamp">{res['timestamp']}</div>
        </div>
        """, unsafe_allow_html=True)

        # Row 3: Tindakan Administratif
        st.markdown("""
        <div class="ews-card">
            <div class="ews-admin-header">
                Tindakan administratif
            </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="ews-primary-btn">', unsafe_allow_html=True)
        if st.button("Jadwalkan sesi konseling", key="btn_counsel", use_container_width=True):
            st.toast("Jadwal konseling dikirim ke kalender penasihat akademik.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div style='height:6px;'></div>", unsafe_allow_html=True)
        if st.button("Kirim notifikasi", key="btn_notif", use_container_width=True):
            st.toast("Notifikasi berhasil dikirim ke mahasiswa.")

        st.markdown("<div style='height:6px;'></div>", unsafe_allow_html=True)
        if st.button("Tambahkan ke daftar pantau", key="btn_watch", use_container_width=True):
            st.toast("Mahasiswa dicatat pada daftar pengawasan prioritas.")

        st.markdown("</div>", unsafe_allow_html=True)

    else:
        # Empty state
        st.markdown("""
        <div class="ews-card">
            <div class="ews-empty-state">
                <div class="ews-empty-title">Menunggu input analisis</div>
                <p class="ews-empty-desc">
                    Isi data mahasiswa pada form di sebelah kiri,
                    lalu klik tombol analisis untuk melihat hasil.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("<hr style='margin-top:2rem;'>", unsafe_allow_html=True)
st.markdown(
    f"<p style='text-align:center; color:#CBD5E1; font-size:11px; margin:0;'>"
    f"© {datetime.now().year} Unit Penjaminan Mutu Akademik — Universitas Edutech. "
    f"Seluruh hak cipta dilindungi.</p>",
    unsafe_allow_html=True,
)