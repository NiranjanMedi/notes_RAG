from langchain_community.document_loaders import PyPDFLoader, PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def load_pdf(file_path: str):
    #Load a single PDF
    loader = PyPDFLoader(file_path)
    return loader.load()


def load_pdfs_from_directory(dir_path: str):
    #Load all PDFs from a directory
    loader = PyPDFDirectoryLoader(dir_path)
    return loader.load()


def split_documents(documents: list[Document], chunk_size: int = 1000, chunk_overlap: int = 200): #to not cut sentences midway
    #Split documents into smaller chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(documents)
