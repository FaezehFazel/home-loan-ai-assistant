import streamlit as st
import requests

st.set_page_config(
    page_title="Home Loan AI Assistant",
    layout="wide",
)

st.title("Agentic AI Home Loan Application Assistant")

st.write(
    "This demo reviews synthetic home loan applications using banking rules, RAG policy retrieval, and Responsible AI controls."
)

application_id = st.text_input("Enter application ID", value="APP-001")

if st.button("Review Application"):
    with st.spinner("Reviewing application..."):
        response = requests.post(
            "http://127.0.0.1:8000/review_application",
            json={"application_id": application_id},
        )

    if response.status_code == 200:
        result = response.json()["result"]
        st.markdown(result)
    else:
        st.error("API request failed.")