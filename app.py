import streamlit as st
from schedule_generator import generate_weekly_schedule

# ----------------- Page Config -----------------
st.set_page_config(page_title="📚 Penjana Jadual Ulang Kaji", layout="centered")

# ----------------- Custom CSS + Animated Background -----------------
st.markdown("""
    <style>
    body {
        margin: 0;
        overflow: hidden;
        height: 100vh;
        background: linear-gradient(270deg, #1e1e2f, #0d0d0d, #1a1a40);
        background-size: 600% 600%;
        color: white;
        animation: gradientBG 25s ease infinite;
    }

    @keyframes gradientBG {
        0% {background-position:0% 50%}
        50% {background-position:100% 50%}
        100% {background-position:0% 50%}
    }

    canvas#bgCanvas {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        z-index: -1;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 850px;
        margin: auto;
    }
    </style>

    <canvas id="bgCanvas"></canvas>
    <script>
    const canvas = document.getElementById("bgCanvas");
    const ctx = canvas.getContext("2d");

    function resizeCanvas() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
    window.addEventListener("resize", resizeCanvas);
    resizeCanvas();

    const particles = [];
    const colors = ["#00f5d4", "#00bbf9", "#9b5de5", "#f15bb5", "#fee440"];

    for (let i = 0; i < 90; i++) {
        particles.push({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            r: Math.random() * 2 + 1,
            dx: (Math.random() - 0.5) * 0.8,
            dy: (Math.random() - 0.5) * 0.8,
            color: colors[Math.floor(Math.random() * colors.length)]
        });
    }

    function drawParticles() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        for (let p of particles) {
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fillStyle = p.color;
            ctx.shadowBlur = 20;
            ctx.shadowColor = p.color;
            ctx.fill();

            p.x += p.dx;
            p.y += p.dy;

            if (p.x < 0 || p.x > canvas.width) p.dx *= -1;
            if (p.y < 0 || p.y > canvas.height) p.dy *= -1;
        }
        requestAnimationFrame(drawParticles);
    }
    drawParticles();
    </script>
""", unsafe_allow_html=True)

# ----------------- Subject List -----------------
subjects = [
    "Bahasa Melayu", "English", "Chinese", "Science", "Mathematics", "Sejarah",
    "Geografi", "Account", "Pendidikan Seni Visual", "Sains Komputer",
    "Pendidikan Moral", "Pendidikan Islam", "Additional Mathematics",
    "Physics", "Biologi", "Chemistry"
]

# ----------------- Sidebar -----------------
st.sidebar.header("⚙️ Tetapan")

category = st.sidebar.selectbox("Pilih Kategori", ["Tingkatan 1-3", "Sastera", "Sains"])

st.sidebar.write("### Pilih Subjek")
select_all = st.sidebar.button("Pilih Semua")
clear_all = st.sidebar.button("Kosongkan Pilihan")

if "selected_subjects" not in st.session_state:
    st.session_state.selected_subjects = []

if select_all:
    st.session_state.selected_subjects = subjects
if clear_all:
    st.session_state.selected_subjects = []

selected_subjects = st.sidebar.multiselect(
    "Subjek",
    options=subjects,
    default=st.session_state.selected_subjects
)
st.session_state.selected_subjects = selected_subjects

# ----------------- Study Settings -----------------
st.sidebar.write("### Tetapan Masa Belajar")
study_hours = st.sidebar.number_input("Jumlah Jam Belajar Seminggu", min_value=5, max_value=100, value=20)
daily_hours = st.sidebar.number_input("Jam Belajar Sehari", min_value=1, max_value=12, value=4)
subjects_per_day = st.sidebar.number_input("Bilangan Subjek Sehari", min_value=1, max_value=6, value=3)

# ----------------- Main Content -----------------
st.title("📚 Penjana Jadual Ulang Kaji")
st.write("Tetapkan kategori, pilih subjek, dan jana jadual ulang kaji anda.")

if st.button("🚀 Jana Jadual"):
    if not selected_subjects:
        st.warning("⚠️ Sila pilih sekurang-kurangnya satu subjek.")
    else:
        schedule = generate_weekly_schedule(
            selected_subjects,
            study_hours,
            daily_hours,
            subjects_per_day
        )
        st.success("✅ Jadual berjaya dijana!")
        st.write(schedule)
