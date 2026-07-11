from fastapi import FastAPI,Form,Request
from fastapi.responses import HTMLResponse
from langchain_core.prompts import ChatPromptTemplate
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from src.helper import download_embeddings,load_pdf_file,filter_to_minimal_docs,text_split
from langchain_pinecone import PineconeVectorStore
from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv
import os
from src.prompts import *

# Create FastAPI App This initializes your web server.
app=FastAPI()


# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates folder
templates = Jinja2Templates(directory="templates")

#---------------------------------------------------------

 # Load environment variables from .env file
load_dotenv()
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")  # os.getenv() retrieves a value from environment variables.


# Load embeddings
embeddings = download_embeddings()


index_name="medical-rag-chatbot"
#Embed each chunk and upsert the embeddings to Pinecone index.

vectors=PineconeVectorStore.from_existing_index(embedding=embeddings, index_name=index_name)


# # Create Retriever retrieve top 3 most similar documents from the index based on the query.
retriever = vectors.as_retriever(
    search_type="similarity",
    search_kwargs={"k":3}
)


OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")



llm=ChatOpenRouter(
    api_key=OPENROUTER_API_KEY,
    model="anthropic/claude-haiku-4.5",
    temperature=0.2,
    max_tokens=1000
    
)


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

##---------------------------------------------

# Home page of Chatbot UI

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="chats.html",
        context={}
    )
    


@app.post("/get")
async def get_response(msg:str =Form(...)):
    try:
         # Retrieve docs
        docs = retriever.invoke(msg)
        
        context=format_docs(docs)
        
        messages=prompt.format_messages(
            context=context,
            input=msg
        )
        
        # LLM call
        response = llm.invoke(messages)

        # ✅ RETURN CLEAN JSON
        return {
            "status": "success",
            "response": response.content
        }

    except Exception as e:
        return {
            "status": "error",
            "response": str(e)
        }
           