from pathlib import Path
import h5py
import numpy as np

def persist_embeddings(embeddings, metadata, output_dir):
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True)
    x=np.asarray(embeddings,dtype=np.float32)
    mm_path=out/"embeddings.memmap"
    mm=np.memmap(mm_path,dtype="float32",mode="w+",shape=x.shape); mm[:]=x; mm.flush()
    h5_path=out/"knowledge_index.h5"
    with h5py.File(h5_path,"w") as h:
        h.create_dataset("embeddings",data=x,compression="gzip",compression_opts=4,chunks=True)
        h.create_dataset("metadata",data=np.asarray(metadata,dtype=object),dtype=h5py.string_dtype("utf-8"))
        h.attrs["rows"],h.attrs["dimensions"]=x.shape
    return str(mm_path),str(h5_path)

def load_hdf5_embeddings(path):
    with h5py.File(path,"r") as h:
        return h["embeddings"][:],h["metadata"].asstr()[:]
