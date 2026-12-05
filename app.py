
import streamlit as s
import requests

s.set_page_config(page_title="CampusHelp AI", page_icon="🎓", layout="centered")

s.markdown("<h1 style='text-align:center;'>CAMPUS HELP AI</h1>", unsafe_allow_html=True)
s.markdown("<p style='text-align:center; color:gray;'>Campus HELP AI is an Assistant to help you know better about NITK<br>" \
"Ask anything about NITK campus Handbook and get a curated answer from AI</p>", unsafe_allow_html=True)

s.divider()

query=s.text_input("Ask Your Question", placeholder="Enter your question here...")

search_mode=s.selectbox(
    "Choose the mode",
    ["semantic","keyword","hybrid","none"],
    format_func=lambda x: {
        "semantic": "Semantic Search",
        "keyword": "Keyword Search",
        "hybrid": "Hybrid Search",
        "none": "No RAG"
    }[x]
)

if s.button("Ask", use_container_width=True):
    if query.strip()=="":
        s.warning("Question is empty, Please Enter a Question!!")

    else:
        try:
            with s.spinner("Generating Answer..."):
                response=requests.post(
                    "http://localhost:8000/ask",
                    json={"query":query,"search_mode":search_mode},
                    timeout=120
                )

                response.raise_for_status()
                result=response.json()

            s.divider()

            s.subheader("Answer")
            s.write(result["answer"])

            if search_mode!="none" and result["sources"]:
                with s.expander("View Sources From Handbook"):
                    for source in result["sources"]:
                        s.markdown(f"**Chunk ID: {source['id']}**")
                        s.write(source["text"])
                        s.divider()

        except requests.exceptions.RequestException:
            s.error("Could not connect to the backend. Make sure FastAPI is running.")


