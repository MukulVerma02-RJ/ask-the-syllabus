import csv
import streamlit as st
from rag import Index, MODEL

st.title("Ask the Syllabus")
st.caption(f"Runs fully on this laptop with {MODEL}. PDF page numbers are shown.")

@st.cache_resource(show_spinner="Reading the document (first run only)...")
def load():
    return Index()

index = load()
q = st.text_input("Your question")
if q:
    with st.spinner("Thinking..."):
        answer, hits, secs = index.ask(q)
    st.write(answer)
    st.caption(f"{secs:.1f} seconds")
    with open("history.csv", "a", newline="", encoding="utf-8-sig") as f:
        csv.writer(f).writerow([q, answer, [p for p, _ in hits], round(secs, 1)])
    for page, text in hits:
        with st.expander(f"Passage from PDF page {page}"):
            st.write(text)
