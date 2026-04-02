# RagDocAI Technical Documentation

RagDocAI is an enterprise-grade **RAG (Retrieval-Augmented Generation)** chatbot application designed to turn static documents into interactive knowledge bases. It combines a Reflex-based frontend UI and Python backend logic with vector search and cloud LLM inference.

---

## System Architecture

```mermaid
graph TD
    User((User)) -->|Uploads PDF/TXT/DOC| Frontend[Reflex Frontend UI]
    User -->|Asks Question| Frontend
    
    subgraph "Application"
        Frontend -->|POST /_upload| API[Reflex HTTP API / Upload Handler]
        API -->|Parse & Chunk| LangChain[LangChain Pipeline]
        LangChain -->|Embeddings| MiniLM[MiniLM-L6-v2]
        MiniLM -->|Store Vectors| ChromaDB[(ChromaDB)]
        
        Frontend -->|Websocket /_event| RAG[Corrective RAG Logic]
        RAG -->|Semantic Search| ChromaDB
        RAG -->|Context Injection| Groq[Groq Cloud LLM]
        Groq -->|Generate Answer| RAG
    end
    
    subgraph "Project Files"
        app.py[app.py]
        rxconfig.py[rxconfig.py]
        RagDocAi[/RagDocAi package]
        Caddyfile[Caddyfile]
        Dockerfile[Dockerfile]
    end
```

---

## Project Structure

- `app.py` - Reflex entrypoint for backend startup and application runtime.
- `rxconfig.py` - Reflex configuration file for app settings, CORS origins, and plugins.
- `RagDocAi/` - Python package containing backend modules, state management, upload handling, and chat logic.
- `RagDocAi/rxconfig.py` - package-level Reflex configuration used by app components.
- `Caddyfile` - Reverse proxy configuration for routing `/_event`, `/ping`, `/_upload`, and `/_health` traffic.
- `Dockerfile` - Container build specification.
- `requirements.txt` - Python package dependencies.
- `runtime.txt` - Python runtime version for deployment.
- `run.sh` - Local startup helper script.
- `documents/` - Uploaded and parsed source documents.
- `uploaded_files/` - Temporary storage for uploaded file content.
- `chroma_db/` - Chroma vector database storage.
- `assets/` - Static assets, images, and UI resources.
- `README.md` - Project overview and setup instructions.

---

## Technology Stack

### Frontend
- **Reflex:** Python-first UI framework for full-stack state management and reactive interfaces.
- **Tailwind CSS:** Styling for modern glassmorphism and responsive design.

### AI Backend
- **LangChain:** Orchestrates document loading, splitting, embeddings, and retrieval.
- **ChromaDB:** Stores document vectors and supports semantic search.
- **Hugging Face MiniLM:** Generates embeddings for document content.
- **Groq Cloud LLM:** Produces answer synthesis and final response generation.

### Infrastructure
- **Caddy:** Reverse proxy for routing WebSocket and HTTP traffic on port `7860`.
- **Docker:** Containerized application packaging.
- **Reflex deployment:** Hosted application running on Reflex deployment infrastructure.

---

## Security & Deployment
- **CORS Settings:** Managed in `rxconfig.py` to allow only authorized domains.
- **Environment-driven configuration:** Secrets and runtime options are supplied through environment variables.
- **Local and container deployment:** Supports running locally via `app.py` or in Docker using `Dockerfile`.

---
**Live Application:** https://ragdocai-silver-wood.reflex.run
