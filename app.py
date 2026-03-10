import streamlit as st
from openai import OpenAI

# Load API key
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# --- Page Config ---
st.set_page_config(
    page_title="Social Media Caption Generator",
    page_icon="📱",
    layout="centered",
)

# --- Custom CSS for Styling ---
st.markdown("""
<style>

body {
    background-color: #0d1117;
}

h1, h2, h3, h4, h5, h6, label {
    color: #e6edf3 !important;
}

/* Box background */
.block-container {
    padding-top: 2rem;
}

/* Social Buttons */
.social-btn {
    background: #1f2731;
    padding: 12px 35px;
    border-radius: 12px;
    color: #fff;
    border: 1px solid #2b3544;
    font-size: 16px;
    cursor: pointer;
    margin-right: 10px;
}

.social-btn-active {
    background: #ff4d4d !important;
}

/* Text input */
.stTextInput > div > div > input {
    background: #161b22;
    color: white;
    padding: 12px;
    border-radius: 10px;
    border: 1px solid #30363d;
}

/* Generate Button */
.stButton > button {
    background: linear-gradient(135deg, #007aff, #00b4ff);
    border-radius: 10px;
    color: white;
    padding: 12px 30px;
    font-size: 17px;
    border: none;
}

.stButton > button:hover {
    opacity: 0.9;
}

</style>
""", unsafe_allow_html=True)

# ------------------------
#   Title Section
# ------------------------
st.markdown("<h1 style='text-align:center;'>📱 Social Media Caption Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#8b949e;'>Unleash catchy, AI-crafted captions with a single click!</p>", unsafe_allow_html=True)

st.write("")

# ------------------------
#   Platform Selector
# ------------------------
col1, col2, col3 = st.columns(3)

with col1:
    insta = st.button("📸 Instagram", key="insta", help="Generate captions for Instagram")

with col2:
    linkedin = st.button("🔗 LinkedIn", key="ln", help="Generate captions for LinkedIn")

with col3:
    twitter = st.button("🐦 Twitter", key="tw", help="Generate captions for Twitter")

# Determine selected platform
platform = "Instagram"
if linkedin:
    platform = "LinkedIn"
elif twitter:
    platform = "Twitter"

# ------------------------
#   Input
# ------------------------
st.markdown("### 🎯 Enter a theme/keyword (e.g., fitness, coding, travel)")
topic = st.text_input("", placeholder="fitness, travel, coding...")

st.write("---")

# ------------------------
#   Generate Caption Function
# ------------------------
def generate_caption(prompt, platform):
    try:
        msg = f"Create an engaging {platform} caption about: {prompt}"

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You generate short, catchy captions."},
                {"role": "user", "content": msg}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"❌ Error: {e}"

# ------------------------
#   Generate Button
# ------------------------
if st.button("✨ Generate Caption"):
    if topic.strip() == "":
        st.warning("Please enter a keyword or theme!")
    else:
        with st.spinner("Crafting your caption..."):
            output = generate_caption(topic, platform)
            st.success(output)
