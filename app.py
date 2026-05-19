import streamlit as st
from google import genai

client = genai.Client(
    api_key=st.secrets["GOOGLE_API_KEY"]
)

st.title("🧠 AI Jurnal Summarizer")

journal = st.text_area("Masukkan jurnal:")

if st.button("Ringkas"):
    if journal.strip() == "":
        st.warning("Jurnal masih kosong!")
    else:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents="Ringkas jurnal berikut:\n" + journal
        )
        st.success("Hasil:")
        st.write(response.text)
