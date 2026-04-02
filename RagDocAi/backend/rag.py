# -------------------------------
# Imports
# -------------------------------

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_community.embeddings import FakeEmbeddings
from dotenv import load_dotenv
import threading
from RagDocAi.db import get_or_create_user_id  # for user_id gen

import os

load_dotenv()

# -------------------------------
# Initialize LLM
# -------------------------------
llm = ChatGroq(
    model='llama-3.1-8b-instant',
    temperature=0.7
)

def invoke_llm(prompt: str):
    """Invoke the LLM with safe network error handling."""
    try:
        return llm.invoke(prompt).content.strip()
    except Exception as e:
        print(f"LLM request failed: {e}")
        return None

# -------------------------------
# Thread-safe multi-user globals
# -------------------------------
user_retrievers = {}
_lock = threading.Lock()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = os.path.dirname(BASE_DIR)
DOCUMENT_PATH = os.path.join(ROOT_DIR, "documents")
ALT_DOCUMENT_PATH = os.path.join(ROOT_DIR, "documentss")
CHROMA_DIR = os.path.join(ROOT_DIR, "chroma_db")

def get_effective_document_path():
    """Choose the active document folder and log the resolved path."""
    if os.path.exists(DOCUMENT_PATH):
        return DOCUMENT_PATH
    if os.path.exists(ALT_DOCUMENT_PATH):
        print(f"⚠️ Using fallback document folder: {ALT_DOCUMENT_PATH}")
        return ALT_DOCUMENT_PATH
    print(f"⚠️ Document folder not found. Expected: {DOCUMENT_PATH}")
    return DOCUMENT_PATH

def build_vectorstore(user_id: str):
    """Build user-specific Chroma collection."""
    with _lock:
        if user_id in user_retrievers:
            print(f"Retriever for {user_id} already exists.")
            return user_retrievers[user_id]
        
        print(f"🔄 Building Vector DB for user {user_id}...")
        from langchain_community.document_loaders import PyPDFLoader, TextLoader, UnstructuredFileLoader
        from langchain_text_splitters import RecursiveCharacterTextSplitter
        from langchain_community.vectorstores import Chroma
        from langchain_huggingface import HuggingFaceEmbeddings
        
        def safe_load_documents(path):
            loader_map = {
                ".pdf": PyPDFLoader,
                ".txt": TextLoader,
                ".docx": UnstructuredFileLoader,
                ".doc": UnstructuredFileLoader,
                ".ppt": UnstructuredFileLoader,
                ".pptx": UnstructuredFileLoader,
            }

            docs = []
            if not os.path.exists(path):
                print(f"⚠️ Document path does not exist: {path}")
                return docs

            files = os.listdir(path)
            if not files:
                print(f"⚠️ No files found in document path: {path}")
                return docs

            print(f"📄 Loading documents from: {path} ({len(files)} files)")
            for filename in files:
                ext = os.path.splitext(filename)[1].lower()
                loader_cls = loader_map.get(ext)
                if loader_cls is None:
                    print(f"⚠️ Skipping unsupported file type: {filename}")
                    continue
                file_path = os.path.join(path, filename)
                try:
                    loader = loader_cls(file_path)
                    docs.extend(list(loader.lazy_load()))
                except Exception as e:
                    print(f"⚠️ Skipping unreadable file {file_path}: {e}")
            return docs

        embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        
        docs = safe_load_documents(get_effective_document_path())
        
        if not docs:
            print("⚠️ No documents found!")
            user_retrievers[user_id] = None
            return None
        
        splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=30)
        splitted_docs = splitter.split_documents(docs)
        
        vectorstore = Chroma.from_documents(
            documents=splitted_docs,
            embedding=embedding_model,
            persist_directory=CHROMA_DIR,
            collection_name=f"docs_{user_id}"
        )
        
        retriever = vectorstore.as_retriever(search_type="mmr", search_kwargs={"k": 3, "lambda_mult": 0.7})
        user_retrievers[user_id] = retriever
        
        print(f"✅ Vector DB ready for user {user_id}")
        return retriever

def get_user_retriever(user_id: str):
    """Thread-safe get/create retriever for user."""
    with _lock:
        if user_id not in user_retrievers or user_retrievers[user_id] is None:
            build_vectorstore(user_id)
        return user_retrievers.get(user_id)


# -------------------------------
# Utility: Format Docs
# -------------------------------
def format_docs(docs):
    context = "\n".join([doc.page_content for doc in docs])
    sources = list(set([doc.metadata.get("source", "unknown") for doc in docs]))
    return context, sources


# -------------------------------
# Corrective RAG
# -------------------------------
def corrective_rag(user_id: str, query: str):
    retriever = get_user_retriever(user_id)

    if retriever is None:
        return "No documents available. Please upload files first.", []

    # -------------------------------
    # Conversational Bypass
    # -------------------------------
    bypass_prompt = f"""
    Is the following user input a simple greeting, a compliment, or a casual conversational remark that does NOT require looking up factual intelligence from a document?
    (Examples: 'hello', 'hi', 'hey', 'who are you', 'how are you', 'thanks')
    
    User Input: "{query}"
    
    Answer STRICTLY with 'YES' or 'NO'. Do not provide any other text.
    """
    
    is_conversational = invoke_llm(bypass_prompt)
    if is_conversational is None:
        return "Connection error: timeout while contacting the LLM. Please check your network and GROQ_API_KEY.", []
    is_conversational = is_conversational.upper()
    if "YES" in is_conversational:
        print("🤖 Conversational Bypass Triggered")
        chat_prompt = f"The user said: '{query}'. Respond to them politely as an intelligent AI assistant. If they are saying hello, warmly greet them and mention you are ready to answer questions based on their uploaded documents. Keep the response concise and friendly."
        response = llm.invoke(chat_prompt).content.strip()
        return response, []

    print("\n🔍 Initial Retrieval")
    retrieved_docs = retriever.invoke(query)
    context, sources = format_docs(retrieved_docs)

    # -------------------------------
    # Relevance Check
    # -------------------------------
    evaluation_prompt = f"""
    Query: {query}

    Retrieved Context:
    {context}

    Are these documents relevant enough to answer the query?
    Respond strictly with YES or NO.
    """

    evaluation = invoke_llm(evaluation_prompt)
    if evaluation is None:
        return "Connection error: timeout while contacting the LLM. Please check your network and GROQ_API_KEY.", []
    print("Relevance Check:", evaluation)

    # -------------------------------
    # Query Rewrite if needed
    # -------------------------------
    if "NO" in evaluation.upper():

        print("✏️ Rewriting Query...")

        rewrite_prompt = f"""
        The query '{query}' did not retrieve relevant documents.
        Rewrite it to improve retrieval quality.
        Only return the improved query.
        """

        improved_query = invoke_llm(rewrite_prompt)
        if improved_query is None:
            return "Connection error: timeout while contacting the LLM. Please check your network and GROQ_API_KEY.", []
        print("Improved Query:", improved_query)

        retrieved_docs = retriever.invoke(improved_query)
        context, sources = format_docs(retrieved_docs)

    # -------------------------------
    # Final Answer
    # -------------------------------
    final_prompt = f"""
    Answer the question using ONLY the context below.

    Context:
    {context}

    Question: {query}

    Also mention the sources used at the end.
    """

    final_answer = invoke_llm(final_prompt)
    if final_answer is None:
        return "Connection error: timeout while contacting the LLM. Please check your network and GROQ_API_KEY.", sources

    return final_answer, sources


# -------------------------------
# Public Function (USED BY UI)
# -------------------------------
def get_answer(user_id: str, query: str):
    retriever = get_user_retriever(user_id)
    if retriever is None:
        return "No documents found. Please upload documents first.", []
    answer, sources = corrective_rag(user_id, query)
    return answer, sources


# -------------------------------
# INITIAL LOAD (RUN ON START)
# -------------------------------
  