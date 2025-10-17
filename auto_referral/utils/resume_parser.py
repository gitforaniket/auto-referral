from typing import Dict
import PyPDF2
from docx import Document

class ResumeParser:
    @staticmethod
    def parse_pdf(file_path: str) -> str:
        """Extract text from PDF resume."""
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ''
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text

    @staticmethod
    def parse_docx(file_path: str) -> str:
        """Extract text from DOCX resume."""
        doc = Document(file_path)
        text = ''
        for paragraph in doc.paragraphs:
            text += paragraph.text + '\n'
        return text

    @classmethod
    def parse_resume(cls, file_path: str) -> str:
        """Parse resume based on file extension."""
        if not isinstance(file_path, str):
            raise ValueError(f"File path must be a string, got {type(file_path)}")
            
        if not file_path:
            raise ValueError("File path cannot be empty")
            
        file_path = file_path.lower()
        if file_path.endswith('.pdf'):
            return cls.parse_pdf(file_path)
        elif file_path.endswith('.docx'):
            return cls.parse_docx(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_path}. Please provide PDF or DOCX file.")