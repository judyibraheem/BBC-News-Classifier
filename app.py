#improved UI using claude

import html
import os

import joblib
import streamlit as st

# ---------- page setup (must be the first Streamlit call) ----------
st.set_page_config(
    page_title="BBC News Classifier",
    page_icon="📰",
    layout="centered",
)

ASSETS = "assets"  # put your generated images in this folder

# Display-only extras: emoji + accent colour per category.
# Unknown categories fall back to DEFAULT_STYLE, so nothing breaks.
CATEGORY_STYLE = {
    "business": ("💼", "#1F6F8B"),
    "entertainment": ("🎬", "#B5446E"),
    "politics": ("🏛️", "#5B4B8A"),
    "sport": ("⚽", "#2E7D4F"),
    "tech": ("💻", "#C2571A"),
}
DEFAULT_STYLE = ("📰", "#14202B")


# ---------- model (unchanged) ----------
@st.cache_resource
def load_model():
    model_path = os.path.join("model", "news_classifier.pkl")
    return joblib.load(model_path)


svm_model = load_model()


# ---------- styling ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

    :root {
        --paper: #EEF1F4;
        --card: #FFFFFF;
        --ink: #14202B;
        --muted: #5A6875;
        --line: #D3DAE1;
        --accent: #0F6B6B;
    }

    html, body, [class*="css"], .stApp {
        font-family: 'IBM Plex Sans', sans-serif;
        color: var(--ink);
    }
    .stApp { background: var(--paper); }

    /* hide default chrome */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 2.5rem; max-width: 760px; }

    /* masthead */
    .masthead {
        border-bottom: 3px solid var(--ink);
        padding-bottom: 0.9rem;
        margin-bottom: 1.6rem;
    }
    .masthead h1 {
        font-family: 'Source Serif 4', serif;
        font-weight: 700;
        font-size: 2.7rem;
        line-height: 1.1;
        letter-spacing: -0.02em;
        margin: 0 0 0.4rem 0;
        padding: 0;
        color: var(--ink);
    }
    .masthead p {
        margin: 0;
        color: var(--muted);
        font-size: 1.02rem;
        max-width: 52ch;
    }

    /* input */
    .stTextArea label p {
        font-weight: 600;
        font-size: 0.95rem;
        color: var(--ink);
    }
    .stTextArea textarea {
        background: var(--card);
        border: 1.5px solid var(--line);
        border-radius: 6px;
        font-family: 'Source Serif 4', serif;
        font-size: 1.05rem;
        line-height: 1.6;
        padding: 1rem;
    }
    .stTextArea textarea:focus {
        border-color: var(--accent);
        box-shadow: 0 0 0 3px rgba(15, 107, 107, 0.18);
    }

    /* button */
    .stButton > button {
        background: var(--ink);
        color: #fff;
        border: none;
        border-radius: 6px;
        padding: 0.7rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: background 0.15s ease, transform 0.1s ease;
    }
    .stButton > button:hover { background: var(--accent); color: #fff; }
    .stButton > button:active { transform: translateY(1px); }
    .stButton > button:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }

    /* result */
    .result {
        background: var(--card);
        border: 1.5px solid var(--line);
        border-left: 8px solid var(--tone);
        border-radius: 6px;
        padding: 1.3rem 1.5rem;
        margin-top: 1.4rem;
        display: flex;
        align-items: center;
        gap: 1.1rem;
        animation: reveal 0.35s ease-out;
    }
    .result .icon { font-size: 2.4rem; line-height: 1; }
    .result .small { color: var(--muted); font-size: 0.9rem; margin: 0; }
    .result .cat {
        font-family: 'Source Serif 4', serif;
        font-weight: 700;
        font-size: 2rem;
        text-transform: capitalize;
        color: var(--tone);
        margin: 0;
        line-height: 1.15;
    }
    @keyframes reveal {
        from { opacity: 0; transform: translateY(6px); }
        to { opacity: 1; transform: none; }
    }
    @media (prefers-reduced-motion: reduce) {
        .result { animation: none; }
        .stButton > button { transition: none; }
    }
    @media (max-width: 600px) {
        .masthead h1 { font-size: 2rem; }
        .result .cat { font-size: 1.6rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- header ----------
hero_path = os.path.join(ASSETS, "hero.png")
if os.path.exists(hero_path):
    st.image(hero_path, use_container_width=True)

st.markdown(
    """
    <div class="masthead">
        <h1>BBC News Classifier</h1>
        <p>Paste a news article and find out which section it belongs in:
        business, entertainment, politics, sport or tech.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- input ----------
article = st.text_area(
    "News article",
    height=240,
    placeholder="Paste the full text of an article here…",
)

# ---------- output ----------
if st.button("Classify"):
    if article:
        prediction = svm_model.predict([article])
        label = str(prediction[0])
        icon, tone = CATEGORY_STYLE.get(label.lower(), DEFAULT_STYLE)

        st.markdown(
            f"""
            <div class="result" style="--tone:{tone}">
                <div class="icon">{icon}</div>
                <div>
                    <p class="small">Predicted category</p>
                    <p class="cat">{html.escape(label)}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        category_img = os.path.join(ASSETS, f"{label.lower()}.png")
        if os.path.exists(category_img):
            st.image(category_img, use_container_width=True)
    else:
        st.warning("Paste an article above, then click Classify.")