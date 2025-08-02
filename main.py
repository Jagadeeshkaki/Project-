import streamlit as st
from tone_rewriter import rewrite_text_with_tone
from tts_generator import generate_audio
from dotenv import load_dotenv
import os

# Load environment variables once here
load_dotenv()

st.set_page_config(page_title="EchoVerse HF", layout="wide")
st.title("🎧 EchoVerse – Audiobook Creator with Hugging Face")

# Step 1: Input text
st.header("Step 1: Input Text")
text_input = st.text_area("Paste your text here", height=200)
file_input = st.file_uploader("Or upload a .txt file", type=['txt'])

input_text = text_input
if file_input:
    input_text = file_input.read().decode("utf-8")

if not input_text:
    st.warning("Please provide some text to continue.")
    st.stop()

# Step 2: Choose tone
st.header("Step 2: Choose Tone")
tone = st.selectbox("Select tone for narration", ["Neutral", "Suspenseful", "Inspiring"])

# Step 3: Rewrite text
if st.button("Rewrite Text"):
    with st.spinner("Rewriting text..."):
        rewritten_text = rewrite_text_with_tone(input_text, tone)
        if rewritten_text.startswith("Error"):
            st.error(rewritten_text)
            st.stop()

        st.success("Text rewritten!")

        st.header("📝 Side-by-Side Comparison")
        col1, col2 = st.columns(2)
        col1.subheader("Original")
        col1.text_area("Original Text", input_text, height=300)
        col2.subheader(f"{tone} Version")
        col2.text_area("Rewritten Text", rewritten_text, height=300)

        st.session_state['rewritten_text'] = rewritten_text

# Step 4: Generate audio
st.header("Step 3: Generate Audio")

if st.button("Generate Audio"):
    if 'rewritten_text' not in st.session_state:
        st.error("Rewrite the text first!")
        st.stop()

    with st.spinner("Generating audio..."):
        audio_file = generate_audio(st.session_state['rewritten_text'])

        if isinstance(audio_file, str) and audio_file.startswith("Error"):
            st.error(audio_file)
        else:
            st.audio(audio_file)
            with open(audio_file, "rb") as f:
                st.download_button("Download Audio", data=f, file_name=audio_file)
