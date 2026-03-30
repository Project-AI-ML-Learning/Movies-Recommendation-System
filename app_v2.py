import streamlit as st
import pickle
import pandas as pd
import joblib

# ─── Page Config ────────────────────────────────────────────────
st.set_page_config(
    page_title="CineMatch — Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─── Load Data ──────────────────────────────────────────────────
@st.cache_data
def load_data():
    with open('movies.pkl', 'rb') as f:
        movies = pd.DataFrame(pickle.load(f))
    similarity_matrix = joblib.load('similarity.joblib')
    return movies, similarity_matrix

movies, similarity_matrix = load_data()
movie_list = movies['title'].values

# ─── Recommendation Logic ────────────────────────────────────────
def get_recommendations(movie_name):
    movie_index = movies[movies['title'] == movie_name].index[0]
    recommendations = similarity_matrix[movie_index]
    movies_list = sorted(enumerate(recommendations), reverse=True, key=lambda x: x[1])[1:6]
    return [movies.iloc[i[0]].title for i in movies_list]

# ─── Custom CSS ──────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

.stApp {
    background: #0a0a0f;
    font-family: 'DM Sans', sans-serif;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── Animated starfield background ── */
.stApp::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
        radial-gradient(1px 1px at 10% 20%, rgba(255,255,255,0.6) 0%, transparent 100%),
        radial-gradient(1px 1px at 30% 60%, rgba(255,255,255,0.4) 0%, transparent 100%),
        radial-gradient(1px 1px at 50% 10%, rgba(255,255,255,0.5) 0%, transparent 100%),
        radial-gradient(1px 1px at 70% 80%, rgba(255,255,255,0.3) 0%, transparent 100%),
        radial-gradient(1px 1px at 85% 35%, rgba(255,255,255,0.6) 0%, transparent 100%),
        radial-gradient(1px 1px at 20% 90%, rgba(255,255,255,0.4) 0%, transparent 100%),
        radial-gradient(1px 1px at 90% 70%, rgba(255,255,255,0.5) 0%, transparent 100%),
        radial-gradient(1px 1px at 45% 45%, rgba(255,255,255,0.3) 0%, transparent 100%),
        radial-gradient(1px 1px at 60% 25%, rgba(255,255,255,0.4) 0%, transparent 100%),
        radial-gradient(1px 1px at 15% 50%, rgba(255,255,255,0.5) 0%, transparent 100%);
    pointer-events: none;
    z-index: 0;
}

/* ── Hero Section ── */
.hero {
    position: relative;
    text-align: center;
    padding: 70px 20px 50px;
    background: linear-gradient(180deg, rgba(229,9,20,0.15) 0%, transparent 100%);
    overflow: hidden;
}

.hero::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(229,9,20,0.5), transparent);
}

.hero-eyebrow {
    font-family: 'DM Sans', sans-serif;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #e50914;
    margin-bottom: 16px;
}

.hero-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: clamp(64px, 10vw, 120px);
    color: #ffffff;
    line-height: 0.9;
    letter-spacing: 2px;
    margin-bottom: 8px;
    text-shadow: 0 0 80px rgba(229,9,20,0.4);
}

.hero-title span {
    color: #e50914;
}

.hero-subtitle {
    font-size: 16px;
    color: rgba(255,255,255,0.45);
    font-weight: 300;
    letter-spacing: 0.5px;
    margin-top: 16px;
}

/* ── Main Content ── */
.main-content {
    max-width: 860px;
    margin: 0 auto;
    padding: 50px 24px 80px;
    position: relative;
    z-index: 1;
}

/* ── Search Card ── */
.search-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 36px 40px;
    backdrop-filter: blur(20px);
    margin-bottom: 40px;
    box-shadow: 0 24px 60px rgba(0,0,0,0.5);
}

.search-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.4);
    margin-bottom: 14px;
}

/* ── Streamlit selectbox overrides ── */
.stSelectbox > div > div {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 12px !important;
    color: #ffffff !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 16px !important;
    min-height: 54px !important;
    transition: border-color 0.2s ease !important;
}

.stSelectbox > div > div:hover {
    border-color: rgba(229,9,20,0.5) !important;
}

.stSelectbox > div > div:focus-within {
    border-color: #e50914 !important;
    box-shadow: 0 0 0 3px rgba(229,9,20,0.15) !important;
}

.stSelectbox label { display: none !important; }

/* ── Button ── */
.stButton > button {
    width: 100% !important;
    background: linear-gradient(135deg, #e50914 0%, #b8070f 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 16px 32px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
    cursor: pointer !important;
    margin-top: 20px !important;
    transition: all 0.25s ease !important;
    box-shadow: 0 8px 32px rgba(229,9,20,0.35) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 40px rgba(229,9,20,0.5) !important;
    background: linear-gradient(135deg, #ff1a26 0%, #cc0810 100%) !important;
}

.stButton > button:active {
    transform: translateY(0px) !important;
}

/* ── Results Section ── */
.results-header {
    text-align: center;
    margin-bottom: 32px;
}

.results-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 36px;
    color: #ffffff;
    letter-spacing: 2px;
}

.results-title span { color: #e50914; }

.results-subtitle {
    font-size: 13px;
    color: rgba(255,255,255,0.35);
    margin-top: 6px;
    letter-spacing: 0.5px;
}

/* ── Movie Card ── */
.movie-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 22px 28px;
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    gap: 20px;
    transition: all 0.25s ease;
    position: relative;
    overflow: hidden;
    animation: slideIn 0.4s ease forwards;
    opacity: 0;
}

.movie-card:nth-child(1) { animation-delay: 0.05s; }
.movie-card:nth-child(2) { animation-delay: 0.10s; }
.movie-card:nth-child(3) { animation-delay: 0.15s; }
.movie-card:nth-child(4) { animation-delay: 0.20s; }
.movie-card:nth-child(5) { animation-delay: 0.25s; }

@keyframes slideIn {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
}

.movie-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    background: linear-gradient(180deg, #e50914, #ff6b6b);
    border-radius: 0 2px 2px 0;
}

.movie-card:hover {
    background: rgba(255,255,255,0.07);
    border-color: rgba(229,9,20,0.3);
    transform: translateX(6px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
}

.movie-rank {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 42px;
    color: rgba(229,9,20,0.2);
    line-height: 1;
    min-width: 52px;
    text-align: center;
    transition: color 0.25s ease;
}

.movie-card:hover .movie-rank {
    color: rgba(229,9,20,0.5);
}

.movie-info { flex: 1; }

.movie-title-text {
    font-size: 18px;
    font-weight: 600;
    color: #ffffff;
    line-height: 1.3;
    margin-bottom: 4px;
}

.movie-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 11px;
    color: rgba(255,255,255,0.35);
    font-weight: 400;
    letter-spacing: 0.5px;
}

.movie-arrow {
    font-size: 18px;
    color: rgba(255,255,255,0.15);
    transition: all 0.25s ease;
}

.movie-card:hover .movie-arrow {
    color: #e50914;
    transform: translateX(4px);
}

/* ── Stats Bar ── */
.stats-bar {
    display: flex;
    justify-content: center;
    gap: 48px;
    padding: 28px 0;
    border-top: 1px solid rgba(255,255,255,0.06);
    border-bottom: 1px solid rgba(255,255,255,0.06);
    margin-bottom: 48px;
}

.stat-item { text-align: center; }

.stat-number {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 32px;
    color: #e50914;
    line-height: 1;
}

.stat-label {
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.3);
    margin-top: 4px;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.08), transparent);
    margin: 32px 0;
}

/* ── Spinner override ── */
.stSpinner > div { border-top-color: #e50914 !important; }

</style>
""", unsafe_allow_html=True)

# ─── Hero ────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">✦ AI-Powered Discovery</div>
    <div class="hero-title">Cine<span>Match</span></div>
    <div class="hero-subtitle">Find your next favourite film in seconds</div>
</div>
""", unsafe_allow_html=True)

# ─── Main Content ────────────────────────────────────────────────
st.markdown('<div class="main-content">', unsafe_allow_html=True)

# Stats Bar
st.markdown(f"""
<div class="stats-bar">
    <div class="stat-item">
        <div class="stat-number">{len(movies):,}</div>
        <div class="stat-label">Movies</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">5</div>
        <div class="stat-label">Recommendations</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">AI</div>
        <div class="stat-label">Powered</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Search Card
st.markdown("""
<div class="search-card">
    <div class="search-label">🎬 Choose a Movie You Love</div>
""", unsafe_allow_html=True)

movie_name = st.selectbox("Select a movie", movie_list, label_visibility="collapsed")

clicked = st.button("✦ Find Similar Movies")

st.markdown("</div>", unsafe_allow_html=True)

# ─── Results ─────────────────────────────────────────────────────
if clicked:
    with st.spinner(""):
        recommendations = get_recommendations(movie_name)

    st.markdown(f"""
    <div class="results-header">
        <div class="results-title">Because you liked <span>{movie_name}</span></div>
        <div class="results-subtitle">Top 5 recommendations based on content similarity</div>
    </div>
    """, unsafe_allow_html=True)

    cards_html = ""
    for i, title in enumerate(recommendations, 1):
        cards_html += f"""
        <div class="movie-card">
            <div class="movie-rank">0{i}</div>
            <div class="movie-info">
                <div class="movie-title-text">{title}</div>
                <div class="movie-badge">⬡ Content Match &nbsp;·&nbsp; Recommended for you</div>
            </div>
            <div class="movie-arrow">→</div>
        </div>
        """
    st.markdown(cards_html, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)