from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class Document:
    doc_id: str
    title: str
    text: str
    doc_type: str = "general"
    source: str = "sample"
    metadata: Dict = field(default_factory=dict)

@dataclass
class Chunk:
    chunk_id: str
    doc_id: str
    title: str
    text: str
    doc_type: str
    entities: List[str] = field(default_factory=list)
