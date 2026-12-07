# GenAI / RAG Ingestion Blueprint (Landing Zone + GenAI)

## Pipeline Flow

1. **Documents:** Enterprise runbooks, `HLD`/`LLD` architecture docs, and operational SOPs stored in `Azure Storage Account (Blob)`.
2. **Chunking:** Split documents into bounded overlapping segments preserving section headers.
3. **Embeddings:** Generate dense vector representations via managed GenAI endpoint inside private `VNet` / `Private Endpoints`.
4. **Store in DB:** Persist chunks + embeddings + metadata in `CosmosDB` / `PostgreSQL` (pgvector) inside `Database Subnet`.
