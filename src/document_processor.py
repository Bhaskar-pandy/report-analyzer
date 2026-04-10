import re
from PyPDF2 import PdfReader
from langchain_text_splitters import CharacterTextSplitter

def clean_text(text):
    """
    Cleans extracted text by removing boilerplate, page numbers, and excess whitespaces
    to ensure precise NLP analysis.
    """
    # Remove noisy words/patterns like Page X, Logos, dates, etc.
    text = re.sub(r'Page \d+ of \d+', '', text)
    text = re.sub(r'Page \d+', '', text)
    # Remove multiple newlines and spaces
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r' +', ' ', text)
    return text.strip()

def get_pdf_text(pdf_docs):
    """
    Extracts raw text from multiple uploaded PDF documents.
    """
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_text_chunks(text):
    """
    Splits the extracted text into manageable chunks for vector embeddings.
    """
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    return chunks
