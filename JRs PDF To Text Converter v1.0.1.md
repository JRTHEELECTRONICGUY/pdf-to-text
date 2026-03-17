# JR's PDF To Text Converter v1.0.1

## Overview
A lightweight, web-based PDF to text extraction tool designed for John Readman's personal use. Simple drag-and-drop interface built with Streamlit for converting PDF documents to clean, readable text.

## Quick Start
```bash
# Navigate to the project
cd ~/.openclaw/pdf-to-text/

# Install dependencies
pip install -r requirements.txt

# Launch the application
streamlit run app.py
```
- Access at: `http://localhost:8501` or network IP `http://[your-ip]:8501`

## Features
- **Fast Upload**: Drag-and-drop PDF files or click to browse
- **Complete Extraction**: Preserves page structure with numbered pages
- **Download Ready**: Auto-generates .txt files with original filename
- **Copy Friendly**: One-click clipboard functionality
- **Clean Interface**: Minimal, distraction-free design

## System Requirements
- Python 3.7+
- Streamlit 1.55.0+ ✓
- PyPDF2 3.0.0+
- Compatible with Windows 11 (current deployment platform)

## Usage Workflow
1. **Upload PDF**: Any PDF file up to 200MB (browser limit)
2. **Extract**: Automatic text extraction with progress indicator
3. **Review**: Real-time text preview in scrollable format
4. **Download**: Click button to save as .txt file
5. **Copy**: Optional clipboard copy for immediate use

## Limitations & Notes
- **Text Quality**: Depends on PDF structure and fonts used
- **Scanned PDFs**: Image-based PDFs may not extract properly
- **Formatting**: Preserves basic structure but may lose complex formatting
- **Language**: Works with any text-based PDF language support

## Technical Stack
- **Frontend**: Streamlit web framework
- **Extractor**: PyPDF2 library for robust PDF parsing
- **Backend**: Pure Python implementation
- **Storage**: Stateless processing - no files stored locally

## Version History
- **v1.0.1**: March 16, 2026 - Initial release with focused text extraction
- **v1.0.x**: Future updates planned for image PDF support and OCR

## Development Notes
- Built for personal use in Barrie, ON
- Added JR branding and version info for longevity
- Streamlit auto-reloads on file changes during development
- Run `streamlit --server.baseUrlPath /pdf-convert` for custom URL mapping

## Support
For issues or feature requests, contact John via telegram @ therealjreadman