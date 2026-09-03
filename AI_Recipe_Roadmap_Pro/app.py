import streamlit as st
from grok_client import GrokClient
from prompts import recipe_prompt, ingredient_analysis_prompt, selected_recipe_prompt

st.set_page_config(
    page_title="SavorAI — Grok Recipe Studio",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------- DESIGN SYSTEM --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --ink: #211d1a;
    --muted: #766e67;
    --cream: #fbf7f0;
    --card: #ffffff;
    --line: #eadfd2;
    --accent: #c86b3c;
    --accent-dark: #9f4e29;
    --soft: #f4eadf;
}

.stApp {
    background: var(--cream);
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] {
    background: #f6eee4;
    border-right: 1px solid var(--line);
}
[data-testid="stSidebar"] * { font-family: 'DM Sans', sans-serif; }

.block-container {
    max-width: 1180px;
    padding-top: 2.2rem;
    padding-bottom: 4rem;
}

.hero {
    background: linear-gradient(135deg, #fffaf3 0%, #f2dfcc 100%);
    border: 1px solid var(--line);
    border-radius: 28px;
    padding: 2.6rem 2.8rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 12px 40px rgba(70, 45, 25, .07);
}

.hero-kicker {
    color: var(--accent-dark);
    text-transform: uppercase;
    letter-spacing: .14em;
    font-size: .76rem;
    font-weight: 700;
    margin-bottom: .65rem;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 3.15rem;
    line-height: 1.05;
    margin: 0;
    color: var(--ink);
}

.hero p {
    color: var(--muted);
    font-size: 1.05rem;
    max-width: 700px;
    margin: .9rem 0 0;
}

.badges {
    display: flex;
    gap: .55rem;
    flex-wrap: wrap;
    margin-top: 1.25rem;
}
.badge {
    background: rgba(255,255,255,.7);
    border: 1px solid rgba(200,107,60,.18);
    border-radius: 999px;
    padding: .42rem .72rem;
    font-size: .82rem;
    color: #5f5045;
}

.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.55rem;
    margin: .5rem 0 .15rem;
}
.section-subtitle {
    color: var(--muted);
    margin-bottom: 1rem;
}

.card {
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 20px;
    padding: 1.35rem 1.4rem;
    box-shadow: 0 8px 26px rgba(70,45,25,.045);
}

.option-card {
    background: #fffdf9;
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 1.05rem 1.1rem;
    min-height: 145px;
}

.option-number {
    color: var(--accent);
    font-size: .75rem;
    text-transform: uppercase;
    letter-spacing: .12em;
    font-weight: 700;
}
.option-card h3 {
    margin: .2rem 0 .45rem;
    font-family: 'Playfair Display', serif;
}
.option-card p { color: var(--muted); font-size: .9rem; }

div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stNumberInput"] input {
    border-radius: 13px;
    border: 1px solid #decfbe;
    background: #fffdf9;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    border-radius: 13px;
    border-color: #decfbe;
    background: #fffdf9;
}

.stButton > button {
    border-radius: 13px;
    min-height: 2.8rem;
    font-weight: 700;
    border: 1px solid #d8c6b5;
    transition: all .15s ease;
}
.stButton > button:hover {
    transform: translateY(-1px);
    border-color: var(--accent);
}

div.stButton > button[kind="primary"] {
    background: var(--accent);
    border-color: var(--accent);
    color: white;
}

div.stButton > button[kind="primary"]:hover {
    background: var(--accent-dark);
    border-color: var(--accent-dark);
}

div[data-testid="stTabs"] button {
    font-weight: 700;
}

.result-wrap {
    background: #fffdf9;
    border: 1px solid var(--line);
    border-radius: 22px;
    padding: 1.5rem 1.6rem;
    margin-top: 1.2rem;
}

.tip {
    background: #f4eadf;
    border-left: 4px solid var(--accent);
    border-radius: 10px;
    padding: .8rem 1rem;
    color: #5d4d41;
    font-size: .9rem;
}

.footer {
    text-align: center;
    color: #95877c;
    font-size: .8rem;
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown("""
<div class="hero">
    <div class="hero-kicker">AI Cooking Studio · Powered by Grok</div>
    <h1>Cook something<br>worth remembering.</h1>
    <p>
        Enter a dish you want to master, or tell us what's already in your kitchen.
        Grok turns it into a clear, measured, step-by-step cooking plan.
    </p>
    <div class="badges">
        <span class="badge">🥕 Ingredient-aware</span>
        <span class="badge">⚖️ Measured quantities</span>
        <span class="badge">👨‍🍳 Step-by-step</span>
        <span class="badge">🔄 Smart substitutions</span>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.markdown("## 🍽️ SavorAI")
    st.caption("Your personal AI cooking companion")
    st.divider()

    st.markdown("### Quick tips")
    st.markdown("""
    **For the best results**
    - Include quantities when you know them.
    - Mention dietary restrictions.
    - Tell the AI how many people you're cooking for.
    - For pantry basics, write what you actually have.
    """)

    st.divider()
    st.caption("Grok API • Streamlit • Python")


# -------------------- CLIENT --------------------
try:
    client = GrokClient()
except ValueError as e:
    st.error(str(e))
    st.info("Copy `.env.example` to `.env` and add your xAI API key, or configure Streamlit Secrets.")
    st.stop()

# -------------------- STATE --------------------
if "ingredient_options" not in st.session_state:
    st.session_state.ingredient_options = None
if "selected_recipe" not in st.session_state:
    st.session_state.selected_recipe = None

# -------------------- TABS --------------------
recipe_tab, pantry_tab = st.tabs([
    "🥘  Build a Recipe",
    "🧺  What's In My Kitchen?"
])

# =========================================================
# RECIPE TAB
# =========================================================
with recipe_tab:
    st.markdown('<div class="section-title">Build a complete recipe</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Start with any dish name and let Grok map out the whole cooking journey.</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        recipe_name = st.text_input(
            "What do you want to cook?",
            placeholder="e.g. Chicken Biryani, Alfredo Pasta, Chocolate Cake",
            label_visibility="visible",
        )

        c1, c2, c3 = st.columns(3, gap="medium")
        with c1:
            servings = st.number_input("Servings", 1, 30, 2)
        with c2:
            skill = st.selectbox("Cooking experience", ["Beginner", "Intermediate", "Advanced"])
        with c3:
            dietary = st.text_input("Dietary preference", value="None", placeholder="e.g. vegetarian, halal")

        st.markdown("<div class='tip'>💡 Tip: If you're a beginner, choose <b>Beginner</b> so Grok includes more visual and timing cues.</div>", unsafe_allow_html=True)
        st.write("")

        generate = st.button("✨  Create My Cooking Roadmap", type="primary", use_container_width=True)

    if generate:
        if not recipe_name.strip():
            st.warning("Tell me the name of a dish first.")
        else:
            prompt = recipe_prompt(
                recipe_name.strip(), servings, skill, dietary.strip() or "None"
            )
            with st.spinner("👨‍🍳 Grok is preparing your roadmap..."):
                try:
                    answer = client.generate(prompt)
                    st.markdown('<div class="result-wrap">', unsafe_allow_html=True)
                    st.markdown(answer)
                    st.markdown('</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Could not generate the recipe: {e}")

# =========================================================
# PANTRY TAB
# =========================================================
with pantry_tab:
    st.markdown('<div class="section-title">Turn your ingredients into dinner</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">No recipe in mind? Tell us what you have and Grok will find the possibilities.</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        ingredients = st.text_area(
            "What's in your kitchen?",
            height=170,
            placeholder=(
                "chicken — 500g\n"
                "rice — 2 cups\n"
                "onions — 2\n"
                "tomatoes — 3\n"
                "yogurt — 1 cup\n"
                "garlic, ginger, spices, oil"
            ),
        )

        c1, c2 = st.columns(2, gap="medium")
        with c1:
            people = st.number_input("Cooking for", 1, 30, 2, key="pantry_people")
        with c2:
            preference = st.text_input(
                "Mood / preference",
                value="None",
                placeholder="e.g. spicy, quick, healthy, desi",
            )

        analyze = st.button("🔎  Find What I Can Make", type="primary", use_container_width=True)

    if analyze:
        if not ingredients.strip():
            st.warning("Add some ingredients first.")
        else:
            prompt = ingredient_analysis_prompt(
                ingredients.strip(), people, preference.strip() or "None"
            )
            with st.spinner("🧠 Grok is sorting your kitchen and finding the best matches..."):
                try:
                    st.session_state.ingredient_options = client.generate(prompt)
                    st.session_state.selected_recipe = None
                except Exception as e:
                    st.error(f"Could not analyze the ingredients: {e}")

    if st.session_state.ingredient_options:
        st.markdown('<div class="result-wrap">', unsafe_allow_html=True)
        st.markdown(st.session_state.ingredient_options)
        st.markdown('</div>', unsafe_allow_html=True)

        st.write("")
        st.markdown('<div class="section-title">Choose your dish</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="section-subtitle">Type the option number or dish name from the suggestions above.</div>',
            unsafe_allow_html=True
        )

        selected = st.text_input(
            "Your selection",
            placeholder="e.g. Option 2 — Creamy Chicken Pasta",
            label_visibility="collapsed",
        )

        if st.button("👨‍🍳  Cook This One", use_container_width=True):
            if not selected.strip():
                st.warning("Choose an option first.")
            else:
                prompt = selected_recipe_prompt(
                    ingredients.strip(),
                    people,
                    preference.strip() or "None",
                    selected.strip(),
                )
                with st.spinner("🔥 Grok is writing your complete recipe..."):
                    try:
                        st.session_state.selected_recipe = client.generate(prompt)
                    except Exception as e:
                        st.error(f"Could not generate the recipe: {e}")

    if st.session_state.selected_recipe:
        st.markdown('<div class="result-wrap">', unsafe_allow_html=True)
        st.markdown(st.session_state.selected_recipe)
        st.markdown('</div>', unsafe_allow_html=True)

# -------------------- FOOTER --------------------
st.markdown("""
<div class="footer">
    SavorAI · Built with Streamlit + Grok · AI recipes should be checked for allergies and food safety before cooking.
</div>
""", unsafe_allow_html=True)

