import numpy as np
from kg_retrieval.pipeline import run_pipeline
from kg_retrieval.indexing import bm25_scores
from kg_retrieval.evaluation import reciprocal_rank_at_k
from kg_retrieval.semantic import cosine_all_pairs

def test_pipeline(tmp_path):
    r=run_pipeline(tmp_path)
    assert len(r["documents"])>=5 and len(r["chunks"])>=5
    assert r["graph"].number_of_nodes()>0
    assert (tmp_path/"knowledge_index.h5").exists()

def test_bm25():
    s=bm25_scores([["ai","risk"],["security"]],["ai"])
    assert s[0]>s[1]

def test_mrr():
    assert reciprocal_rank_at_k({"b"},["a","b"])==.5

def test_cosine():
    x=np.array([[1,0],[0,1]],dtype=np.float32)
    assert np.allclose(np.diag(cosine_all_pairs(x)),1)
