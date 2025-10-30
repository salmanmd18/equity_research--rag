import streamlit as st

st.set_page_config(page_title="Equity / News Research RAG")
st.title("Equity / News Research RAG")

with st.form("research_form"):
    ticker = st.text_input("Ticker symbol")
    urls = st.text_area("Source URLs (one per line)")
    question = st.text_area("Research question")
    submitted = st.form_submit_button("Submit")

if submitted:
    st.info("API not implemented yet. This form will connect to the backend in future blocks.")
