from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb
from rank_bm25 import BM25Okapi
import re
from huggingface_hub import InferenceClient

reader = PdfReader("data/campus_handbook.pdf")

text=""

for page in reader.pages:
    text+=page.extract_text() or ""

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks=text_splitter.split_text(text)
chunk_ids=[]


for i in range(len(chunks)):
     chunk_id = f"chunk_{i}"
     chunk_ids.append(chunk_id)



model=SentenceTransformer( "sentence-transformers/all-MiniLM-L6-v2")
embeddings=model.encode(chunks)

 
     
client = chromadb.PersistentClient(
    path="./chroma_db"
)
collection = client.get_or_create_collection(
    name="campus_handbook"
)

collection.upsert(
    ids=chunk_ids,
    documents=chunks,
    embeddings=embeddings.tolist()
)

tokenized_chunks = []

for chunk in chunks:
    words = re.findall(r"\b\w+\b", chunk.lower())
    tokenized_chunks.append(words)

bm25 = BM25Okapi(tokenized_chunks)


def keyword_search(query, k=3):
    query_words = re.findall(r"\b\w+\b", query.lower())

    scores = bm25.get_scores(query_words)

    top_indices = scores.argsort()[::-1][:k]

    results = []

    for index in top_indices:
        results.append({
            "id": chunk_ids[index],
            "text": chunks[index],
            "score": float(scores[index])
        })

    return results



def semantic_search(query, k=3):

    # Convert the query into an embedding
    query_embedding = model.encode([query])

    # Search ChromaDB for the nearest vectors
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=k
    )

    retrieved_chunks = []

    for i in range(len(results["ids"][0])):

        retrieved_chunks.append({
            "id": results["ids"][0][i],
            "text": results["documents"][0][i],
            "score": results["distances"][0][i]
        })

    return retrieved_chunks


def hybrid_search(query, k=3):

    # getting the top k ranked chunks from both the searches
    keyword_results = keyword_search(query, k=k)
    semantic_results = semantic_search(query, k=k)

    
    rrf_scores = {}

    
    for rank, result in enumerate(keyword_results, start=1):
        chunk_id = result["id"]
        rrf_scores[chunk_id] = 1/(60+rank)

    
    for rank, result in enumerate(semantic_results, start=1):
        chunk_id=result["id"]

        score=1/(60+ rank)
        rrf_scores[chunk_id] = rrf_scores.get(chunk_id, 0) + score

    # sorting the chunks acc to the final rrf scores so that we can give the final rankings for top k results of hybrid search
    ranked_chunks = sorted(
        rrf_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    #maps each specific chunk to the text inside it 
    chunk_lookup = dict(zip(chunk_ids, chunks))

    results = []

    for chunk_id, score in ranked_chunks[:k]:
        results.append({
            "id": chunk_id,
            "text": chunk_lookup[chunk_id],
            "score": score
        })

    return results


print(f"THE TOTAL NO. OF CHUNKS CREATED ARE {len(chunks)}")


if __name__ == "__main__":
       

    test_questions = {
        "Q1 - Exact match": "What is Form-12B used for?",
        "Q2 - Conceptual": "What happens if I miss a test because I'm sick?",
        "Q3 - Mixed": "What happens if I apply for medical condonation, and why is it required?",
        "Q4 - Direct factual": "What is the hostel curfew time?"
    }

    search_methods = {
        "Keyword": keyword_search,
        "Semantic": semantic_search,
        "Hybrid": hybrid_search
    }

    for question_type, query in test_questions.items():

        print("\n\n====================================")
        print(question_type)
        print("Question:", query)
        print("====================================")

        for method_name,search_function in search_methods.items():

            print(f"\n--- {method_name} ---")

            results = search_function(query, k=3)

            for rank, result in enumerate(results, start=1):
                print(f"\nrank: {rank}")
                print("Chunk_ID:", result["id"])
                print("Text:", result["text"][:300])




   

