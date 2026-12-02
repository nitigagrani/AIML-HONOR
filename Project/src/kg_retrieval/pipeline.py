from pathlib import Path
import pandas as pd
from .ingestion import DocumentParser,Chunker,EntityExtractor
from .indexing import RetrievalIndex,entity_tables
from .semantic import dense_demo_embeddings
from .storage import persist_embeddings
from .graph import build_knowledge_graph

SAMPLE=[
("ai_governance","AI Governance Policy","Acme Analytics established an AI Governance Board in 2024. The board reviews model risk, data privacy, audit trails, and responsible machine learning deployment. High impact systems require human oversight and documented approval.","policy"),
("security","Enterprise Security Standard","The Security Operations team manages identity access, encryption, incident response, and vulnerability management. ISO 27001 controls guide the annual security audit and risk assessment.","standard"),
("data_platform","Data Platform Architecture","The Data Engineering group operates a lakehouse platform with Spark, Delta tables, metadata catalogues, and lineage tracking. Data quality checks run before production pipelines publish curated datasets.","architecture"),
("hr_learning","Employee Learning Program","Human Resources launched a learning program in 2025. Employees can access Python, machine learning, information retrieval, and leadership courses through the internal learning portal.","hr"),
("privacy","Data Privacy Procedure","The Privacy Office defines retention schedules, consent management, data minimization, and access review procedures. Personal data exports require approval and an auditable business purpose.","policy"),
("incident","Incident Response Playbook","The Security Operations team classifies incidents by severity, assigns an incident commander, preserves forensic evidence, and documents remediation actions after containment.","runbook"),
]

def build_demo_corpus():
    parser=DocumentParser()
    return [parser.parse_text(*row) for row in SAMPLE]

def run_pipeline(output_dir="outputs",chunk_size=65,overlap=12):
    docs=build_demo_corpus()
    chunks=Chunker(chunk_size,overlap).split(docs)
    extractor=EntityExtractor()
    for c in chunks:c.entities=[f"{v} [{t}]" for v,t in extractor.extract(c.text)]
    index=RetrievalIndex().fit(chunks)
    counts,co=entity_tables(chunks)
    graph=build_knowledge_graph(chunks)
    embeddings=dense_demo_embeddings([c.text for c in chunks])
    mm,h5=persist_embeddings(embeddings,[f"{c.chunk_id}|{c.title}|{c.doc_type}" for c in chunks],output_dir)
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True)
    index.frame.to_csv(out/"chunk_index.csv",index=False)
    counts.to_csv(out/"entity_counts.csv",index=False); co.to_csv(out/"entity_cooccurrence.csv",index=False)
    pd.DataFrame([{"node":n,**d} for n,d in graph.nodes(data=True)]).to_csv(out/"graph_nodes.csv",index=False)
    pd.DataFrame([{"source":a,"target":b,**d} for a,b,d in graph.edges(data=True)]).to_csv(out/"graph_edges.csv",index=False)
    return {"documents":docs,"chunks":chunks,"index":index,"entities":counts,"cooccurrence":co,
            "graph":graph,"embeddings":embeddings,"memmap_path":mm,"h5_path":h5,"output_dir":str(out)}
