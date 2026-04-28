import os
import streamlit as st
from dotenv import load_dotenv
from rag import build_vector_store, query_policies
from vision import analyze_image
from generator import generate_formal_response

load_dotenv()

st.set_page_config(page_title="Company Policy Assistant", page_icon="🏢", layout="wide")

st.title("🏢 Company Policy Assistant")
st.caption("Ask questions about company policies — optionally upload a workplace image for compliance analysis.")

# --- Sidebar: Policy document management ---
with st.sidebar:
    st.header("📂 Policy Documents")

    uploaded_files = st.file_uploader(
        "Upload policy PDFs",
        type=["pdf"],
        accept_multiple_files=True,
    )

    if uploaded_files:
        policies_dir = os.path.join(os.path.dirname(__file__), "policies")
        os.makedirs(policies_dir, exist_ok=True)

        for uf in uploaded_files:
            save_path = os.path.join(policies_dir, uf.name)
            with open(save_path, "wb") as f:
                f.write(uf.read())

        st.success(f"{len(uploaded_files)} file(s) saved to policies folder.")

    if st.button("Build / Refresh Vector Store", type="primary"):
        policies_dir = os.path.join(os.path.dirname(__file__), "policies")
        with st.spinner("Building vector store from policy documents..."):
            vector_store_id = build_vector_store(policies_dir)
            if vector_store_id:
                st.session_state["vector_store_id"] = vector_store_id
                st.success("Vector store ready.")
            else:
                st.error("No PDFs found in the policies folder. Upload some first.")

    if "vector_store_id" in st.session_state:
        st.info(f"Vector store active")

# --- Main area ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Ask a Policy Question")
    question = st.text_area(
        "Your question",
        placeholder="e.g. How many vacation days am I entitled to? What is the remote work policy?",
        height=120,
    )

    image_file = st.file_uploader(
        "Optional: Upload a workplace image for compliance analysis",
        type=["jpg", "jpeg", "png"],
    )

    if image_file:
        st.image(image_file, caption="Uploaded image", use_container_width=True)

    generate_email = st.checkbox("Also generate a formal HR email response", value=True)

    submit = st.button("Get Policy Answer", type="primary", disabled=not question)

with col2:
    st.subheader("Response")

    if submit:
        if "vector_store_id" not in st.session_state:
            st.error("Please build the vector store first using the sidebar.")
        else:
            vector_store_id = st.session_state["vector_store_id"]
            image_context = ""

            if image_file:
                with st.spinner("Analyzing image..."):
                    image_bytes = image_file.read()
                    image_context = analyze_image(image_bytes, question)
                with st.expander("Image Analysis"):
                    st.write(image_context)

            with st.spinner("Retrieving relevant policies..."):
                policy_answer = query_policies(question, vector_store_id, image_context)

            st.markdown("#### Policy Guidance")
            st.write(policy_answer)

            if generate_email:
                with st.spinner("Generating formal response..."):
                    formal_response = generate_formal_response(policy_answer, question, image_context)

                st.markdown("#### Formal HR Email")
                st.info(formal_response)
