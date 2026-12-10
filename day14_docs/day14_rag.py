from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS_FOLDER = Path("day14_docs")


def load_documents():
    documents = []
    for file_path in DOCS_FOLDER.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        documents.append({"filename": file_path.name, "content": text})
    return documents


def split_into_chunks(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        chunk = text[start:start + chunk_size]
        if chunk.strip():
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def create_knowledge_base():
    knowledge_base = []
    for document in load_documents():
        for chunk in split_into_chunks(document["content"]):
            knowledge_base.append({
                "filename": document["filename"],
                "content": chunk
            })
    return knowledge_base


def search_documents(question, knowledge_base):
    texts = [item["content"] for item in knowledge_base]
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(texts + [question])
    scores = cosine_similarity(vectors[-1], vectors[:-1]).flatten()
    best_index = scores.argmax()
    return knowledge_base[best_index], scores[best_index]

if __name__ == "__main__":
    knowledge_base = create_knowledge_base()
    print("Total documents:", len(load_documents()))
    print("Total chunks:", len(knowledge_base))

   question = "What is FastAPI?"
    result, score = search_documents(question, knowledge_base)

    print("\nQuestion:", question)
    print("Retrieved Document:", result["filename"])
    print("Relevant Content:", result["content"])
    print("Similarity Score:", round(score, 3))