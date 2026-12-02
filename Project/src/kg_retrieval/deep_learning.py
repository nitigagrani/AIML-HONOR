def optional_transformer_status():
    status={}
    for name in ("torch","transformers","sentence_transformers","fastai"):
        try:
            module=__import__(name); status[name]=getattr(module,"__version__","installed")
        except Exception:status[name]="not installed"
    return status

def finetuning_steps():
    return ["Prepare query / positive passage / hard-negative triples.",
            "Fine-tune a bi-encoder with contrastive loss.",
            "Mine hard negatives using the current retriever.",
            "Train a cross-encoder on query-passage relevance labels.",
            "Evaluate on held-out MRR@10 and nDCG@10."]
