# vector-forge-rag-assignment

# CampusHelp AI 🎓

CampusHelp AI is a Retrieval-Augmented Generation (RAG) application built as a college assignment to help students query the NITK campus handbook. By combining traditional keyword search with modern semantic search, the system retrieves relevant chunks of information from the handbook and uses Google's Gemini AI to generate clear, context-aware answers. 

## Features

* **Multiple Search Modes:** Compare answers generated using Semantic, Keyword, Hybrid, or No RAG search methods.
* **Hybrid Search Implementation:** Combines keyword and semantic scores using Reciprocal Rank Fusion (RRF).
* **Source Transparency:** The frontend UI includes an expandable section to view the exact chunk IDs and text retrieved from the handbook.
* **Fallback Handling:** Instructs the LLM to admit when information is not present in the handbook, rather than guessing.

## Technologies Used

* **Python** – Core programming language
* **FastAPI** – Backend API framework
* **Streamlit** – Frontend user interface
* **Google Gemini API** – LLM for answer generation (Model: `gemini-3.5-flash-lite`)
* **Hugging Face Sentence Transformers** – Embedding generation (`sentence-transformers/all-MiniLM-L6-v2`)
* **ChromaDB** – Vector database for storing and querying semantic embeddings
* **BM25 (`rank_bm25`)** – Keyword-based search algorithm
* **LangChain (`RecursiveCharacterTextSplitter`)** – Document chunking

## Project Structure

```text
CAMPUS_AI/
├── data/
│   └── campus_handbook.pdf
├── chroma_db/
├── app.py
├── backend.py
├── retriever.py
├── requirements.txt
└── .env
```

## How the System Works (RAG Pipeline)

1. **Document Processing:** The `retriever.py` script reads `campus_handbook.pdf` using `pypdf`.
2. **Chunking:** The extracted text is split into smaller overlapping segments (500 character chunks with a 50 character overlap) using `RecursiveCharacterTextSplitter`. Every chunk gets a unique ID.
3. **Indexing:** 
   * *Semantic Index:* Chunks are converted into vector embeddings using the `all-MiniLM-L6-v2` model and stored locally in ChromaDB.
   * *Keyword Index:* Chunks are tokenized and indexed using the BM25Okapi algorithm.
4. **Retrieval:** When a user asks a question, the backend retrieves the top 3 most relevant chunks based on the selected search mode.
5. **Generation:** The retrieved chunks are passed as context to the Gemini API with a strict prompt to answer the question *only* using the provided text.

## Search Methods Explained

| Search Mode | Description |
| :--- | :--- |
| **Keyword Search** | Uses the BM25 algorithm to find chunks containing the exact words used in the user's query. |
| **Semantic Search** | Converts the user's query into an embedding and uses ChromaDB to find chunks that are conceptually similar, even if the exact words differ. |
| **Hybrid Search** | Retrieves the top results from both Keyword and Semantic searches, then re-ranks them using Reciprocal Rank Fusion (RRF) with a constant of `k=60`. |
| **No RAG** | A baseline mode that sends the question directly to Gemini without any context from the handbook. Used to test the LLM's raw knowledge and compare it against the RAG pipeline. |

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd CAMPUS_AI
   ```

2. **Create and activate a Python virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API Key:**
   Create a `.env` file in the root directory and add your Google Gemini API key:
   ```env
   gemini_key=YOUR_GEMINI_API_KEY
   ```
   > ⚠️ **IMPORTANT:** Never commit your `.env` file to GitHub. Ensure it is added to your `.gitignore` file to protect your API keys.

5. **Initialize the Database:**
   Run the retriever script once to parse the PDF, generate embeddings, and create the ChromaDB collection:
   ```bash
   python retriever.py
   ```

## How to Run the Application

You need two terminal windows to run both the backend and frontend simultaneously.

**Terminal 1: Start the FastAPI Backend**
```bash
uvicorn backend:app --reload
```
*The backend will run on `http://localhost:8000`*

**Terminal 2: Start the Streamlit Frontend**
```bash
streamlit run app.py
```
*The frontend will open in your browser at `http://localhost:8501`*

## API Endpoint Details

**URL:** `/ask`  
**Method:** `POST`

**Request Body:**
```json
{
  "query": "What is the hostel curfew time?",
  "search_mode": "hybrid"
}
```
*`search_mode` accepts: `"keyword"`, `"semantic"`, `"hybrid"`, or `"none"`.*

**Response:**
```json
{
  "quesstion": "What is the hostel curfew time?",
  "answer": "According to the campus handbook, the hostel curfew time is 10:00 PM.",
  "sources": [
    {
      "id": "chunk_42",
      "text": "...students must return to their respective hostels by the curfew time of 10:00 PM...",
      "score": 0.01639
    }
  ]
}
```

## Screenshots

*(Replace these placeholders with actual screenshots of your running app)*

![Frontend UI - Asking a question](placeholder_frontend_ui.png)
*Streamlit interface showing the search modes.*

![Frontend UI - Viewing Sources](placeholder_sources.png)
*Viewing retrieved context chunks directly in the UI.*

## Limitations / Notes

* **Hallucinations:** While the Retrieval-Augmented Generation (RAG) architecture heavily restricts the LLM to answering from the provided context, RAG does *not* completely eliminate hallucinations. The model may occasionally misinterpret the provided chunks.
* **Accuracy:** The quality of the Hybrid Search heavily relies on the chunk size (500 characters) and the RRF constant (`k=60`). These hyperparameters can be tuned further for better precision.
