
import streamlit as st
from src.answer_question import generate_answer


st.set_page_config(
    page_title="Cyclone Document Assistant",
    page_icon="📘",
    layout="wide"
)

st.title("📘 Cyclone Document Q&A Assistant")

st.write(
    "Ask questions about cyclone separators, their operation, "
    "maintenance and emission control. Answers are extracted "
    "from technical documents using Retrieval-Augmented Generation (RAG)."
)

st.divider()

question = st.text_input(
    "Enter your question",
    placeholder="Example: How does a cyclone separator work?"
)

if st.button("Get Answer", type="primary"):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("Searching technical documents..."):

            answer, sources = generate_answer(question)

        st.subheader("Generated Answer")
        st.write(answer)

        st.subheader("Source Citations")

        if sources:

            for source in sources:
                st.write(f"📄 {source}")

        else:

            st.info("No relevant source documents found.")

st.divider()

st.caption(
    "Powered by FAISS, Sentence Transformers and Streamlit."
)
