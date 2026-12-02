# The service is an HTTP API built with FastAPI

RAG-as-a-service is used only through an HTTP API built with FastAPI: callers upload documents and ask questions over HTTP. We chose this over a CLI script or a chat web UI because an API is what makes it a *service*, and it lets a CLI or UI be added later as thin clients on top, without reaching into the retrieval code.
