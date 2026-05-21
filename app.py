from flask import Flask, render_template, request
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
import ollama

app = Flask(__name__)

# LOAD PDF
loader = PyPDFLoader("data/sample.pdf")
documents = loader.load()

# SPLIT TEXT
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

# CREATE EMBEDDINGS
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# STORE IN FAISS
db = FAISS.from_documents(chunks, embeddings)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():

    question = request.form["question"]

    # SEARCH SIMILAR CHUNKS
    docs = db.similarity_search(question)

    context = docs[0].page_content

    prompt = f"""
    Answer using this context:

    {context}

    Question:
    {question}
    """

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response["message"]["content"]

    return {"answer": answer}

if __name__ == "__main__":
    app.run(debug=True)