# Viva Guide & Rubric Checklist

## Concepts to explain
- Chunking breaks long documents into overlapping passages to preserve local context.
- TF-IDF ranks by term importance; BM25 adds term-frequency saturation and document-length normalization.
- A knowledge graph stores document and entity nodes connected by `MENTIONS` edges.
- MRR@10 is the reciprocal rank of the first relevant result, averaged across queries.
- Cosine similarity is the dot product of L2-normalized vectors.
- Memmap provides disk-backed arrays; HDF5 stores compressed datasets and metadata.
- IVF-style search assigns vectors to centroids before narrowing candidate search.

## Rubric checklist
- [ ] Unit I: parsing, encoding fallback, chunking, entity extraction, TF-IDF/BM25, co-occurrence tables.
- [ ] Unit II: expert-labelled relevance set, MRR@10, Patsy/statsmodels analysis, supervised hybrid reranker evaluation.
- [ ] Unit III: validate cosine matrix, benchmark Numba kernel and centroid search against NumPy baseline.
- [ ] Unit IV: memmap/HDF5 round-trip, storage/time report, PCA/t-SNE visualization and scale test.
- [ ] Unit V: Spark corpus deduplication, wheel build, fine-tuned bi-encoder and cross-encoder evaluation.

## Honest implementation boundaries
Rule-based NER and hashing embeddings are demo baselines, not transformer-quality entity recognition or semantic embeddings. The current sample corpus is small, not a 10M-vector benchmark. Spark and transformer training require additional environment setup and labelled data.
