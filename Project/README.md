# Assignment 52: Enterprise Knowledge-Graph & Semantic Document Retrieval Pipeline

**Domain:** NLP & Information Retrieval · **Course:** Advanced Python for Machine Learning · **Marks:** 30

A modular Python application for document parsing, overlapping chunking, entity extraction, document–entity knowledge graphs, TF-IDF/BM25 retrieval, retrieval analytics, dense-vector similarity, and memmap/HDF5 persistence. A Streamlit dashboard provides an interactive interface.

## Rubric mapping

| Unit | Assignment requirement | Included implementation |
|---|---|---|
| I | OOP, file I/O, exceptions, Pandas | `DocumentParser`, `Chunker`, `EntityExtractor`, `EncodingFallbackError`, TF-IDF/BM25 and entity co-occurrence tables |
| II | Patsy, statsmodels, scikit-learn | MRR@10 evaluation table, Patsy OLS formula with query length, lexical overlap, document type and interaction; hybrid reranker baseline |
| III | NumPy, strides, ufuncs, Numba | normalized all-pairs cosine matrix, Numba `@guvectorize` scoring kernel and `@njit(parallel=True)` centroid search |
| IV | memmap/HDF5 and visualization | float32 embedding memmap, compressed HDF5 metadata, interactive graph and similarity views |
| V | PySpark, wheel, deep learning | optional Spark dedup module, setuptools wheel packaging, documented bi-encoder/cross-encoder fine-tuning integration |

## Run locally

Python 3.10–3.12 recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501`. On Windows, use `run_dashboard.bat` after installing dependencies.

Command-line run:

```bash
python run_project.py
```

Tests:

```bash
pip install pytest
pytest -q
```

Build wheel:

```bash
pip install build
python -m build --wheel
```

## Add your own documents

Place `.txt` or `.md` files in `data/sample_docs`, then extend `build_demo_corpus()` in `src/kg_retrieval/pipeline.py` to parse them. Do not commit confidential enterprise documents.

## Scope and limitations (read before submission)

- The bundled corpus is a small deterministic demonstration corpus, not a production enterprise index.
- Entity extraction is transparent rule-based NER. Replace it with spaCy or transformer NER and evaluate against labelled entities for production.
- Dense demo embeddings use a deterministic hashing vectorizer, not a pretrained semantic transformer. Replace with a sentence-transformer for semantic-grade embeddings.
- The assignment mentions 10M+ embeddings. This project demonstrates memmap/HDF5 patterns on a small sample; it does **not** claim to store ten million real vectors by default.
- Demo relevance labels are illustrative. Report MRR@10 formally only on reviewed query-document judgments.
- The transformer fine-tuning workflow requires labelled query-positive-negative triples and model downloads; it is not represented as a completed training run.
- PySpark is optional and requires Java. Windows local Spark may need Hadoop utilities; core dashboard does not invoke Spark.
- Numba can take extra time on first run while compiling kernels.

## Academic integrity

Record the experiments you actually run, understand the modules you submit, and follow your institution's AI-use policy. Cite external datasets, pretrained models and libraries.
