import pandas as pd
import statsmodels.formula.api as smf
from sklearn.ensemble import HistGradientBoostingRegressor

def reciprocal_rank_at_k(relevant_ids,retrieved_ids,k=10):
    for rank,item in enumerate(retrieved_ids[:k],1):
        if item in relevant_ids:return 1.0/rank
    return 0.0

def fit_retrieval_analysis(experiments):
    data=experiments.copy()
    if data.empty:return None
    if len(data)<8:data=pd.concat([data]*4,ignore_index=True)
    try:
        return smf.ols("mrr10 ~ query_length + lexical_overlap + C(document_type) + query_length:lexical_overlap",data=data).fit()
    except Exception:
        return None

class HybridReranker:
    def __init__(self):
        self.model=HistGradientBoostingRegressor(max_iter=80,learning_rate=.08,max_leaf_nodes=7,random_state=42)
        self.fitted=False
    def fit(self,frame):
        cols=["tfidf_score","bm25_score","query_overlap","title_match"]
        if len(frame)>=4:
            self.model.fit(frame[cols].fillna(0),frame["relevance"].astype(float)); self.fitted=True
        return self
    def rerank(self,frame):
        out=frame.copy()
        cols=["tfidf_score","bm25_score","query_overlap","title_match"]
        out["hybrid_score"]=self.model.predict(out[cols].fillna(0)) if self.fitted else .45*out.tfidf_score+.55*out.bm25_score
        return out.sort_values("hybrid_score",ascending=False)
