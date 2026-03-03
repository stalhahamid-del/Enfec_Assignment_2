import streamlit as st
import requests

st.title("🔍 AI Document Search")

search_type = st.radio(
    "Search Type",
    ["Keyword Search", "Semantic Search"]
)

query = st.text_input("Enter your query")

if st.button("Search"):

    if search_type == "Keyword Search":
        url = "http://127.0.0.1:8000/api/keyword-search/"
    else:
        url = "http://127.0.0.1:8000/api/semantic-search/"

    response = requests.get(url, params={"q": query})

    if response.status_code == 200:
        results = response.json()

        if len(results) == 0:
            st.info("No results found")
        else:
            for doc in results:
                st.subheader(doc["title"])
                st.write(doc["content"])
                st.divider()
    else:
        st.error("Backend error")