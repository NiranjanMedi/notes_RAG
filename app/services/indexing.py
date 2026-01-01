import uuid
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


# Summarization chain
chain = (
    {"doc": lambda x: x.page_content}
    | ChatPromptTemplate.from_template("Summarize the following document:\n\n{doc}")
    | ChatOpenAI(model="gpt-4o-mini")
    | StrOutputParser()
)


def index_documents(documents: list[Document], vectorstore, docstore) -> list[str]:
    """Index documents using multi-representation indexing.

    - Generates summaries and stores them as vectors
    - Stores full documents in document store

    Args:
        documents: List of documents to index
        vectorstore: Vector store instance (you'll create this)
        docstore: Document store instance (you'll create this)

    Returns:
        List of document IDs
    """
    doc_ids = [str(uuid.uuid4()) for _ in documents]

    # Generate summaries
    summaries = chain.batch(documents, {"max_concurrency": 5})

    # Create summary documents with doc_id reference
    summary_docs = [
        Document(page_content=summary, metadata={"doc_id": doc_id})
        for summary, doc_id in zip(summaries, doc_ids)
    ]

    # TODO: Add summaries to vector store
    # vectorstore.add_documents(summary_docs)

    # TODO: Add full documents to document store
    # docstore.mset([(doc_id, doc.page_content) for doc_id, doc in zip(doc_ids, documents)])

    return doc_ids
