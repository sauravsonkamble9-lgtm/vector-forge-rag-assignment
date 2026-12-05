
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal
from retriver import keyword_search,semantic_search,hybrid_search
app = FastAPI()#this is our fastapi class object 
import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
from google import genai

load_dotenv()

client=genai.Client(api_key=os.getenv("gemini_key"))



class AskRequest(BaseModel):
    query: str
    search_mode: Literal["keyword", "semantic", "hybrid", "none"]


@app.post("/ask")
def ask(request: AskRequest):
    query = request.query
    search_mode = request.search_mode

    sources = []

    if search_mode == "keyword":
        sources = keyword_search(query, k=3)

    elif search_mode == "semantic":
        sources = semantic_search(query, k=3)

    elif search_mode == "hybrid":
        sources = hybrid_search(query, k=3)

    elif search_mode == "none":
        sources = []

    context = ""
   
    if search_mode=="none":
        prompt=f"""
            answer this question ,question is {request.query},
            answer in general context,no handbook or context is provided,Answer:"""
    else:
        for source in sources:
                context += f"\n[{source['id']}]\n{source['text']}\n"

        prompt = f"""
        You are CampusHelp AI.

        Answer the student's question using ONLY the provided context.
        Cite the Chunk ID(s) used.

        If the answer is not in the context, reply:
        'I could not find this information in the campus handbook.'

        Context:
        {context}

        Question:
        {query}

        Answer:
        """

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config={
        "temperature": 0.2,
        "max_output_tokens": 600
        }
    )

    answer = response.text


    return {"quesstion":query,
            "answer":answer,"sources":sources}
