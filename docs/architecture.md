```mermaid
flowchart LR
  A[YouTube API / Reddit PRAW] --> B[Clean + dedupe]
  B --> C[LLM tagger<br/>Pydantic schema]
  C --> D[(SQLite<br/>tags + FTS5)]
  C --> E[(FAISS<br/>embeddings)]
  Q[User question] --> R{Router}
  R -->|counts / trends| S[SQL tools]
  R -->|quotes| T[Hybrid retrieval]
  S --> G[Grader]
  T --> G
  G -->|weak| W[Rewrite query] --> R
  G -->|good| Y[Synthesizer<br/>cited quotes]
  Y --> U[Streamlit UI]
```