import networkx as nx

def build_knowledge_graph(chunks):
    g=nx.Graph()
    for c in chunks:
        dn=f"doc:{c.doc_id}"; g.add_node(dn,kind="document",label=c.title)
        for e in c.entities:
            en=f"entity:{e}"; g.add_node(en,kind="entity",label=e)
            g.add_edge(dn,en,relation="MENTIONS")
    return g
