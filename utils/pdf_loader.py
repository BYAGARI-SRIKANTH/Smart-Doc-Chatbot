import PyPDF2
import io


def load_pdf(uploaded_file) -> str:
    """Extract text from an uploaded PDF file."""
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
    text = ""
    for page_num, page in enumerate(pdf_reader.pages):
        page_text = page.extract_text()
        if page_text:
            text += f"\n[Page {page_num + 1}]\n{page_text}"
    return text.strip()


def load_txt(uploaded_file) -> str:
    """Read text from an uploaded TXT file."""
    return uploaded_file.read().decode("utf-8")
