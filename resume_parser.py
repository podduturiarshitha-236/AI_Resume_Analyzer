from pypdf import PdfReader
from docx import Document

# Function to read PDF files
def extract_pdf_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text

# Function to read DOCX files
def extract_docx_text(uploaded_file):
    doc = Document(uploaded_file)
    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text