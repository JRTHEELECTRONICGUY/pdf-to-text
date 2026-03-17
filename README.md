# PDF to Text Converter

A simple web-based PDF to text converter built with Streamlit.

## Features
- Upload PDF files via drag-and-drop or file browser
- Extract text from all pages with page numbers
- Download extracted text as .txt file
- Copy text to clipboard functionality
- Clean, minimal interface

## Usage

### Running the app:
```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

### Access the app:
- Runs on `http://localhost:8501` by default
- Upload your PDF file
- View and download the extracted text

## Requirements
- Python 3.7+
- Streamlit
- PyPDF2

## Notes
- Extracted text formatting depends on PDF quality
- Some PDFs (especially image-based scans) may not work well with pure text extraction