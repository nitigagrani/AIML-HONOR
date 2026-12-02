import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/"src"))
from kg_retrieval.pipeline import run_pipeline

if __name__=="__main__":
    r=run_pipeline("outputs")
    print(f"Indexed {len(r['documents'])} documents into {len(r['chunks'])} chunks")
    print(f"Knowledge graph: {r['graph'].number_of_nodes()} nodes / {r['graph'].number_of_edges()} edges")
    print(f"HDF5 saved: {r['h5_path']}")
