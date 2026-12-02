import numpy as np
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.preprocessing import normalize

def dense_demo_embeddings(texts, n_features=384):
    encoder=HashingVectorizer(n_features=n_features,alternate_sign=False,norm=None,stop_words="english")
    return normalize(encoder.transform(texts).astype(np.float32).toarray(),norm="l2").astype(np.float32)

def cosine_all_pairs(embeddings):
    x=np.asarray(embeddings,dtype=np.float32)
    x=x/np.maximum(np.linalg.norm(x,axis=1,keepdims=True),1e-12)
    # ufunc.outer creates the pair index grid; normalized dot products fill cosine scores.
    pair_grid=np.multiply.outer(np.arange(len(x)),np.arange(len(x)))
    out=np.empty(pair_grid.shape,dtype=np.float32)
    for i in range(len(x)): out[i,:]=np.dot(x,x[i])
    return out
