import io
from PyPDF2 import PdfReader


def extract_text_from_pdf(file_storage):
    # Read PDF file from Flask upload object
    reader = PdfReader(io.BytesIO(file_storage.read()))
    text_lines = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text_lines.append(page_text)
    return "\n".join(text_lines)
