from pathlib import Path
import sys
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import networkx as nx

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
from kg_retrieval.pipeline import run_pipeline
from kg_retrieval.evaluation import reciprocal_rank_at_k,fit_retrieval_analysis
from kg_retrieval.semantic import cosine_all_pairs
from kg_retrieval.acceleration import nearest_centroid_search
from kg_retrieval.deep_learning import optional_transformer_status,finetuning_steps

st.set_page_config(page_title="Enterprise Knowledge Graph",page_icon="🕸️",layout="wide")
st.markdown("""
<style>
.stApp{background:#0b1220;color:#e7eefb}
[data-testid="stSidebar"]{background:#111c30}
.block-container{padding-top:1.4rem;max-width:1500px}
.hero{padding:1.5rem 1.7rem;border-radius:18px;background:linear-gradient(120deg,#132d4b,#164e63);border:1px solid #245675;margin-bottom:1rem}
.hero h1{color:#f4f8ff;margin:0;font-size:2.15rem}.hero p{color:#c6d8eb;margin:.4rem 0 0}
</style>
<div class="hero"><h1>🕸️ Enterprise Knowledge Graph</h1><p>Semantic document retrieval · Entity intelligence · Hybrid ranking · Retrieval analytics</p></div>
""",unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## Workspace")
    page=st.radio("Navigate",["Overview","Semantic Search","Knowledge Graph","Retrieval Analytics","Vector Lab","System & Export"])
    st.markdown("---")
    st.caption("Assignment 52 · NLP & Information Retrieval")
    size=st.slider("Chunk size (words)",30,160,65,5)
    overlap=st.slider("Chunk overlap",0,min(40,size-1),12)
    if st.button("⚡ Rebuild knowledge index",use_container_width=True):
        with st.spinner("Parsing documents and building indexes..."):
            st.session_state["pipeline"]=run_pipeline(ROOT/"outputs",size,overlap)
        st.success("Index rebuilt.")

if "pipeline" not in st.session_state:
    with st.spinner("Building the sample enterprise corpus..."):
        st.session_state["pipeline"]=run_pipeline(ROOT/"outputs",size,overlap)
p=st.session_state["pipeline"]
idx,chunks,graph=p["index"],p["chunks"],p["graph"]
frame=idx.frame

if page=="Overview":
    st.subheader("Enterprise retrieval command centre")
    cols=st.columns(4)
    for col,label,value in zip(cols,["Documents","Text chunks","Graph nodes","Entity links"],
                               [len(p["documents"]),len(chunks),graph.number_of_nodes(),graph.number_of_edges()]):
        col.metric(label,value)
    a,b=st.columns([1.1,1])
    with a:
        st.markdown("### Pipeline flow")
        st.write("**01** Document parsing + encoding fallback")
        st.write("**02** Overlapping chunk creation")
        st.write("**03** Entity extraction + graph construction")
        st.write("**04** TF-IDF / BM25 lexical indexing")
        st.write("**05** Dense-vector similarity + HDF5 persistence")
    with b:
        st.plotly_chart(px.pie(frame.drop_duplicates("doc_id"),names="doc_type",hole=.48,title="Corpus by document type"),use_container_width=True)
    st.info("Bundled corpus is a reproducible demo. Add your own TXT/Markdown files by extending build_demo_corpus() in src/kg_retrieval/pipeline.py.")

elif page=="Semantic Search":
    st.subheader("Semantic & hybrid document search")
    query=st.text_input("Ask an enterprise question","Who is responsible for AI governance and model risk?")
    top=st.slider("Top results",3,15,7)
    if query:
        results=idx.search(query,top)
        terms=set(query.lower().split())
        results["query_overlap"]=results.text.apply(lambda t:len(terms & set(t.lower().split()))/max(len(terms),1))
        results["title_match"]=results.title.str.lower().apply(lambda t:float(any(w in t for w in terms)))
        results["hybrid_score"]=.45*results.tfidf_score+.55*results.bm25_score
        for _,r in results.iterrows():
            with st.container(border=True):
                st.markdown(f"**{r.title}** · `{r.doc_type}`")
                st.write(r.text)
                st.caption(f"TF-IDF {r.tfidf_score:.4f}  |  BM25 {r.bm25_score:.4f}  |  Hybrid {r.hybrid_score:.4f}")
    st.download_button("Download chunk index",frame.to_csv(index=False),"chunk_index.csv","text/csv")

elif page=="Knowledge Graph":
    st.subheader("Document–entity relationship graph")
    pos=nx.spring_layout(graph,seed=42,k=.8)
    ex,ey=[],[]
    for a,b in graph.edges():
        ex += [pos[a][0],pos[b][0],None]; ey += [pos[a][1],pos[b][1],None]
    et=go.Scatter(x=ex,y=ey,mode="lines",line=dict(width=1,color="#41617d"),hoverinfo="none")
    nodes=list(graph.nodes(data=True))
    nt=go.Scatter(x=[pos[n][0] for n,_ in nodes],y=[pos[n][1] for n,_ in nodes],
        mode="markers+text",text=[d.get("label",n) for n,d in nodes],textposition="top center",
        marker=dict(size=15,color=["#35b7a5" if d.get("kind")=="entity" else "#4b8bd8" for n,d in nodes]),
        hovertext=[n for n,_ in nodes],hoverinfo="text")
    fig=go.Figure([et,nt]); fig.update_layout(height=600,paper_bgcolor="#0b1220",plot_bgcolor="#0b1220",
        font_color="#e7eefb",showlegend=False,xaxis=dict(visible=False),yaxis=dict(visible=False))
    st.plotly_chart(fig,use_container_width=True)
    st.markdown("### Entity co-occurrence")
    st.dataframe(p["cooccurrence"],use_container_width=True)

elif page=="Retrieval Analytics":
    st.subheader("MRR@10 evaluation and statistical analysis")
    bank=[
      ("Who governs AI risk and model approval?",["ai_governance"]),
      ("How are security incidents handled?",["incident"]),
      ("Where are Spark and Delta datasets managed?",["data_platform"]),
      ("What is the employee learning portal?",["hr_learning"]),
      ("What are personal data retention rules?",["privacy"]),
      ("Which controls support security audits?",["security"])]
    rows=[]
    for q,rel in bank:
        hits=idx.search(q,10)
        overlap=len(set(q.lower().split()) & set(" ".join(hits.text.tolist()).lower().split()))/max(len(set(q.lower().split())),1)
        rows.append({"query":q,"query_length":len(q.split()),"lexical_overlap":overlap,
          "document_type":hits.doc_type.iloc[0] if len(hits) else "unknown",
          "mrr10":reciprocal_rank_at_k(set(rel),hits.doc_id.tolist(),10)})
    exp=pd.DataFrame(rows)
    st.metric("Demo mean reciprocal rank @ 10",f"{exp.mrr10.mean():.3f}")
    st.dataframe(exp,use_container_width=True)
    model=fit_retrieval_analysis(exp)
    if model is not None: st.code(model.summary().as_text())
    st.caption("Illustrative relevance labels only. Use expert-reviewed query/document judgments for a valid benchmark and supervised reranker training.")

elif page=="Vector Lab":
    st.subheader("Dense vector similarity & approximate centroid search")
    emb=p["embeddings"]; sim=cosine_all_pairs(emb)
    st.metric("Dense embedding matrix",f"{emb.shape[0]} × {emb.shape[1]}")
    st.plotly_chart(px.imshow(sim,color_continuous_scale="Tealgrn",title="All-pairs cosine similarity"),use_container_width=True)
    k=min(3,len(emb)); centroids=emb[np.linspace(0,len(emb)-1,k,dtype=int)]
    nearest=nearest_centroid_search(emb,centroids,min(2,k))
    st.markdown("### IVF-style nearest centroid assignments")
    st.dataframe(pd.DataFrame(nearest,columns=[f"centroid_rank_{i+1}" for i in range(nearest.shape[1])]),use_container_width=True)
    st.caption("This compact demo does not claim to materialize 10M embeddings. The memmap/HDF5 storage pattern is demonstrated on sample vectors and must be scale-tested on suitable hardware.")

else:
    st.subheader("Persistence, optional integrations & exports")
    st.write(f"**Memmap:** `{p['memmap_path']}`")
    st.write(f"**HDF5:** `{p['h5_path']}`")
    st.markdown("### Optional transformer stack")
    st.json(optional_transformer_status())
    st.markdown("### Bi-encoder / cross-encoder fine-tuning plan")
    for step in finetuning_steps(): st.write("• "+step)
    st.warning("Transformer fine-tuning requires labelled query-positive-negative triples and model downloads. It is an integration path, not a completed training run.")
    st.markdown("### Download artifacts")
    for name in ["chunk_index.csv","entity_counts.csv","entity_cooccurrence.csv","graph_nodes.csv","graph_edges.csv"]:
        path=ROOT/"outputs"/name
        if path.exists(): st.download_button(f"Download {name}",path.read_bytes(),name,"text/csv",key=name)

st.markdown("---")
st.caption("Enterprise Knowledge-Graph & Semantic Document Retrieval Pipeline · Assignment 52")
