import re
from collections import Counter
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

TOKEN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_+#.-]+")
def tokenize(text):
    return [t.lower() for t in TOKEN_RE.findall(text)]

class RetrievalIndex:
    def fit(self, chunks):
        self.frame = pd.DataFrame([{"chunk_id":c.chunk_id,"doc_id":c.doc_id,"title":c.title,
            "text":c.text,"doc_type":c.doc_type,"entities":c.entities} for c in chunks])
        if self.frame.empty: raise ValueError("No chunks to index")
        self.tokens=[tokenize(t) for t in self.frame.text]
        self.vectorizer=TfidfVectorizer(ngram_range=(1,2), min_df=1, stop_words="english")
        self.matrix=self.vectorizer.fit_transform(self.frame.text)
        return self
    def search(self, query, top_k=10):
        q=self.vectorizer.transform([query])
        tfidf=(self.matrix @ q.T).toarray().ravel()
        bm=bm25_scores(self.tokens,tokenize(query))
        order=np.argsort(bm)[::-1][:top_k]
        out=self.frame.iloc[order].copy()
        out["tfidf_score"]=tfidf[order]; out["bm25_score"]=bm[order]
        return out.sort_values(["bm25_score","tfidf_score"],ascending=False)

def bm25_scores(corpus_tokens, query_tokens, k1=1.5, b=.75):
    n=len(corpus_tokens)
    if not n:return np.array([])
    lengths=np.array([len(x) for x in corpus_tokens],dtype=float)
    avgdl=max(lengths.mean(),1.)
    df=Counter()
    for toks in corpus_tokens: df.update(set(toks))
    scores=np.zeros(n)
    for term in query_tokens:
        freq=df.get(term,0)
        if not freq: continue
        idf=np.log(1+(n-freq+.5)/(freq+.5))
        for i,toks in enumerate(corpus_tokens):
            tf=toks.count(term)
            denom=tf+k1*(1-b+b*lengths[i]/avgdl)
            if denom:scores[i]+=idf*tf*(k1+1)/denom
    return scores

def entity_tables(chunks):
    rows=[]
    for c in chunks:
        rows.extend([{"chunk_id":c.chunk_id,"doc_id":c.doc_id,"entity":e} for e in c.entities])
    entity_df=pd.DataFrame(rows,columns=["chunk_id","doc_id","entity"])
    if entity_df.empty:
        return entity_df,pd.DataFrame(columns=["entity_a","entity_b","weight"])
    counts=entity_df.groupby("entity").agg(mentions=("entity","size"),documents=("doc_id","nunique")).reset_index()
    pairs=[]
    for _,g in entity_df.groupby("doc_id"):
        unique=sorted(set(g.entity))
        pairs.extend((unique[i],unique[j]) for i in range(len(unique)) for j in range(i+1,len(unique)))
    co=pd.DataFrame(pairs,columns=["entity_a","entity_b"])
    co=co.value_counts().rename("weight").reset_index() if len(co) else pd.DataFrame(columns=["entity_a","entity_b","weight"])
    return counts,co
