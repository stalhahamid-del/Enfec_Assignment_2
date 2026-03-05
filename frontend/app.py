import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/search/"

st.set_page_config(
    page_title="Semantic Search",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 AI Semantic Search System")

st.write("Search documents using embeddings and vector database")

query = st.text_input("Enter your search query")

if st.button("Search"):

    if query:

        with st.spinner("Searching..."):

            try:

                response = requests.get(
                    API_URL,
                    params={"query": query}
                )

                results = response.json()

                if len(results) == 0:
                    st.warning("No results found")

                else:

                    st.success(f"{len(results)} results found")

                    for result in results:

                        st.markdown("---")

                        st.subheader(result["title"])

                        st.write(result["content"])

                        st.caption(f"Similarity Score: {result['score']}")

            except Exception as e:

                st.error(f"Error connecting to API: {e}")

    else:

        st.warning("Please enter a query")