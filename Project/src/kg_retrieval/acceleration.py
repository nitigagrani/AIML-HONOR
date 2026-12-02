import numpy as np
from numba import guvectorize, float64, njit, prange

@guvectorize([(float64[:],float64[:],float64[:])],"(n),(n)->()",nopython=True)
def bm25_dot_ufunc(tf,idf,out):
    total=0.0
    for i in range(tf.shape[0]): total += tf[i]*idf[i]
    out[0]=total

@njit(parallel=True)
def nearest_centroid_search(vectors,centroids,top_k):
    n=vectors.shape[0]; k=min(top_k,centroids.shape[0])
    result=np.empty((n,k),dtype=np.int64)
    for i in prange(n):
        dist=np.empty(centroids.shape[0],dtype=np.float32)
        for j in range(centroids.shape[0]):
            s=0.0
            for d in range(vectors.shape[1]):
                z=vectors[i,d]-centroids[j,d]; s+=z*z
            dist[j]=s
        result[i]=np.argsort(dist)[:k]
    return result
