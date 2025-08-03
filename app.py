import streamlit as st
from main import summarize_text, fetch_text_from_url

st.set_page_config(page_title="Text Summarizer", page_icon="📝")

st.title("Text Summarizer")
st.write("Summarize articles, notes, or web content with ease using AI!")

input_type = st.radio("Input Type", ["Paste Text", "Enter URL"])

if input_type == "Paste Text":
    text = st.text_area("Enter text to summarize", height=200)
else:
    url = st.text_input("Enter URL to summarize")
    text = fetch_text_from_url(url) if url else ""

max_length = st.slider("Max Summary Length", 50, 300, 150)
min_length = st.slider("Min Summary Length", 20, 100, 40)

if st.button("Summarize"):
    if not text or "Error" in text:
        st.error("Please provide valid text or URL.")
    else:
        with st.spinner("Generating summary..."):
            summary = summarize_text(text, max_length, min_length)
            st.subheader("Summary")
            st.write(summary)

st.markdown("---")
st.markdown("Built with ❤️ using Hugging Face Transformers and Streamlit")