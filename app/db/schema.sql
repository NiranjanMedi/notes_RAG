CREATE TABLE IF NOT EXISTS docs(
    doc_id UUID PRIMARY KEY,
    page_content TEXT NOT NULL,
    metadata JSONB
);

CREATE TABLE IF NOT EXISTS summary_vectors(
    doc_id UUID PRIMARY KEY REFERENCES docs(doc_id),
    embedding vector(1536)
);