import streamlit as st
import PyPDF2
import io
from pathlib import Path

st.set_page_config(
    page_title="JR's PDF To Text Converter v1.0.1", 
    page_icon="📄"
)

st.title("📄 JR's PDF to Text Converter v1.0.1")
st.markdown("_by John Readman - Simple & Fast PDF Text Extraction_")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    st.success(f"File uploaded: {uploaded_file.name}")
    
    # Read PDF content
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text_content = ""
    
    # Extract text from all pages
    with st.spinner("Extracting text..."):
        for page_num, page in enumerate(pdf_reader.pages):
            text_content += f"--- Page {page_num + 1} ---\n"
            text_content += page.extract_text() + "\n\n"
    
    # Display results
    st.subheader("Extracted Text:")
    st.text_area("", text_content, height=400)
    
    # Download button
    st.download_button(
        label="Download text file",
        data=text_content,
        file_name=f"{Path(uploaded_file.name).stem}.txt",
        mime="text/plain"
    )
    
    # Copy to clipboard button
    if st.button("Copy to Clipboard"):
        st.code(text_content)
        st.success("Text copied to clipboard!")

st.markdown("---")
st.markdown("**JR's PDF To Text Converter v1.0.1** • Developed in Barrie, ON • Built with Streamlit & PyPDF2")