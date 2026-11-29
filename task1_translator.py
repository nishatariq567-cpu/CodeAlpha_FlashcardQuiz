# TASK 1: Language Translation Tool
# Run: streamlit run task1_translator.py
import io
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

st.set_page_config(page_title="Language Translator", page_icon="🌍")
st.title("🌍 Language Translation Tool")

langs = GoogleTranslator().get_supported_languages(as_dict=True)  # name -> code
names = sorted(langs.keys())

col1, col2 = st.columns(2)
src = col1.selectbox("From", ["auto"] + names, index=0)
tgt = col2.selectbox("To", names, index=names.index("urdu") if "urdu" in names else 0)

text = st.text_area("Enter text", height=150)

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            source = "auto" if src == "auto" else langs[src]
            result = GoogleTranslator(source=source, target=langs[tgt]).translate(text)
            st.session_state["result"] = result
            st.session_state["tgt_code"] = langs[tgt]
        except Exception as e:
            st.error(f"Translation failed: {e}")

if "result" in st.session_state:
    st.subheader("Translation")
    st.success(st.session_state["result"])
    st.code(st.session_state["result"], language=None)  # has a copy button
    if st.button("🔊 Listen"):
        try:
            buf = io.BytesIO()
            gTTS(st.session_state["result"], lang=st.session_state["tgt_code"]).write_to_fp(buf)
            st.audio(buf.getvalue(), format="audio/mp3")
        except Exception as e:
            st.error(f"Speech not available for this language: {e}")
