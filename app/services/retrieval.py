from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI


def retrieve_and_generate(question: str, retriever, model: str = "gpt-4o-mini") -> str:
    """Retrieve relevant documents and generate a response.

    Args:
        question: User's question
        retriever: MultiVectorRetriever instance (you'll create this)
        model: OpenAI model to use for generation

    Returns:
        Generated response
    """
    # TODO: Retrieve relevant documents
    # docs = retriever.invoke(question)

    # TODO: Combine retrieved documents into context
    # context = "\n\n---\n\n".join([...])

    # Generate response
    prompt = ChatPromptTemplate.from_template(
        """Answer the question based on the following context from class notes.

Context:
{context}

Question: {question}

Answer:"""
    )

    chain = prompt | ChatOpenAI(model=model) | StrOutputParser()

    # TODO: Invoke chain with context and question
    # return chain.invoke({"context": context, "question": question})

    pass  # Replace with your implementation
