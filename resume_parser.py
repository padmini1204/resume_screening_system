import fitz  # For PDF files (PyMuPDF)
import docx  # For DOCX files
import os


def extract_text_from_pdf(file_path):
    text = ""
    pdf = fitz.open(file_path)
    for page in pdf:
        text += page.get_text()
    return text


def extract_text_from_docx(file_path):
    doc = docx.Document(file_path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text


def extract_text(file_path):
    _, ext = os.path.splitext(file_path)

    if ext.lower() == ".pdf":
        return extract_text_from_pdf(file_path)

    elif ext.lower() == ".docx":
        return extract_text_from_docx(file_path)

    else:
        raise ValueError("Unsupported file format. Please upload PDF or DOCX.")
