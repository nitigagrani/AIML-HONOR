from pathlib import Path
import re
from .models import Document, Chunk
from .exceptions import EncodingFallbackError, InvalidDocumentError

class DocumentParser:
    ENCODINGS = ("utf-8", "utf-8-sig", "cp1252", "latin-1")
    def parse_file(self, path):
        path = Path(path)
        raw = path.read_bytes()
        for encoding in self.ENCODINGS:
            try:
                text = raw.decode(encoding).strip()
                break
            except UnicodeDecodeError:
                continue
        else:
            raise EncodingFallbackError(f"Could not decode {path}")
        if not text:
            raise InvalidDocumentError(f"Empty document: {path}")
        return Document(path.stem, path.stem.replace("_"," ").title(), text,
                        "markdown" if path.suffix.lower()==".md" else "text", str(path))
    def parse_text(self, doc_id, title, text, doc_type="general"):
        if not text or not text.strip():
            raise InvalidDocumentError("Document text cannot be empty")
        return Document(str(doc_id), title, text.strip(), doc_type, "manual")

class Chunker:
    def __init__(self, chunk_size=110, overlap=20):
        if chunk_size < 10 or overlap < 0 or overlap >= chunk_size:
            raise ValueError("Require chunk_size >= 10 and 0 <= overlap < chunk_size")
        self.chunk_size, self.overlap = int(chunk_size), int(overlap)
    def split(self, documents):
        chunks, step = [], self.chunk_size-self.overlap
        for doc in documents:
            words = doc.text.split()
            for start in range(0, max(1,len(words)), step):
                part = words[start:start+self.chunk_size]
                if part:
                    chunks.append(Chunk(f"{doc.doc_id}::c{len(chunks)}", doc.doc_id,
                                        doc.title, " ".join(part), doc.doc_type))
                if start+self.chunk_size >= len(words):
                    break
        return chunks

class EntityExtractor:
    PATTERNS = {
        "ORG": r"\b[A-Z][A-Za-z&.-]*(?:\s+[A-Z][A-Za-z&.-]*){0,2}\b",
        "ACRONYM": r"\b[A-Z]{2,6}\b",
        "YEAR": r"\b(?:19|20)\d{2}\b",
        "EMAIL": r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b",
    }
    def extract(self, text):
        found=[]
        for label, pattern in self.PATTERNS.items():
            for value in re.findall(pattern, text):
                if len(value.strip()) > 1 and value not in {"The","This","That"}:
                    found.append((value.strip(), label))
        return list(dict.fromkeys(found))
