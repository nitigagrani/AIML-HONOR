class RetrievalPipelineError(Exception):
    pass

class EncodingFallbackError(RetrievalPipelineError):
    pass

class InvalidDocumentError(RetrievalPipelineError):
    pass
