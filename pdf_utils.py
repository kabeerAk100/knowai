"""PDF text extraction utilities."""

from pypdf import PdfReader


def extract_text_from_pdf(pdf_file):
    """
    Extract all text from a PDF file.

    Args:
        pdf_file: File path (str) or file-like object (BytesIO from Streamlit upload).

    Returns:
        str: The extracted text from all pages.
    """
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text
