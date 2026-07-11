from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    """You are a medical helpful assistant. Use only the provided context to answer the question.
    if you don't know the answer, say you don't know. Do not use any information that is not in the context. 
    Always use all the relevant information from the context to answer the question. 
    Always cite the source of the information you use in your answer. 
    If there are multiple sources, cite all of them. Do not make up any information or sources. Always be concise and to the point.

Context:
{context}

Question: {input}"""
)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)