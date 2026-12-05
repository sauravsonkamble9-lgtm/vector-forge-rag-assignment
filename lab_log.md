**LAB LOG**

**1. Give one example where No RAG hallucinated, and explain how RAG fixed it.**

for the question "What is form-12B used for?", the no RAG model gave an answer based on its general knowledge even though the information about Form12B was not present in campus handbook. This show that without RAG, the model can sometimes give information which is not actually present in the given data.

But when we used RAG, the system first retrieved the relevant chunks from the handbook and passed them to the LLM. Since Form-12B was not mentioned in the retrieved chunks, the model gave the not found response instead of making up an answer. So basically, RAG helped in reducing hallucinations by making the LLM answer based on the information available in the handbook.

**2. Where did Keyword beat Semantic? Where did Semantic beat Keyword? How did Hybrid perform?**

keyword search performed better for the exact match query (Q1), where it retrieved chunks containing information about academic forms. It was useful because the query contained specific terms which were also present in the handbook.

Semantic search performed better for the conceptual query (Q2), where it ranked chunk 30 as first. This chunk contained information about make-up exams, even though the query didn't use the exact wordings present in the handbook. It also performed better for Q4, where it ranked chunk 58 first, which contained the hostel entry time rule.

Hybrid search combined the top 3 results of both Keyword and Semantic search using RRF. It performed well for Q1, Q2 and Q3, but for Q4 it ranked chunk 58 third, whereas Semantic search ranked it first. This shows that combining both methods doesn't always give the best result, as sometimes an individual search method can retrieve more relevant information depending on the query.

Overall, each search method had its own advantages, and no specific method performed best for all the queries consistently.

**3. Did the app safely refuse the unanswerable question? Why or why not?**

yes the app safely refused to answer when the retrieved information was not sufficient to answer the question. for example, in Q1, Form-12B was not mentioned in the handbook. Similarly, in Q3, the retrieved chunk contained information about missing examinations and make-up exams, but it didn't clearly explain medical condonation or why it was required.

In both cases, the model gave the not found response instead of generating an answer using its own assumptions. This was because we instructed the LLM in our prompt to answer only using the provided context and give the fallback response if the required information was not available.

So this helped us avoid getting answers which were not supported by the information in our handbook.

**Key Takeaways from Section II**

- **Indexing:** section 2 explains how documents are processed and divided into smaller chunks before storing them for retrieval, we implemented this in CampusHelp AI by using Recursive Character Text Splitter tool to split text of the handbook pdf , with a chunk size of 500 characters and an overlap of 50 characters btwn 2 consecutive chukns so that no information is broken down or lost completley due to splitting of text into chunks(if no overlap the info at the breakage point can be lost so we do overlapping, it maintains the overall context). This helped us divide the campus handbook into smaller parts so that relevant information could be retrieved easily.each of the chunk would now be given ids so as to have reference to the search results of each type,the chunks would portray the information taht each search type thinks is most important for it.

- **Retrieval:** Section II explains how relevant information is retrieved from the indexed documents based on the user's query. We implemented Keyword Search using BM25 and Semantic Search using Hugging Face embeddings with ChromaDB.In keyword Search, BM25 calculates the relevance of each chunk based on the matching words and their frequency in the query and chunks.for semantic search we converted each of our chunks into a multidimensional vectors ,those values or numbers are stored in a list and are the embeddings, those embedding values eventually decide which chunk has similar meaning to the query vecctor(which is also converted to list of numbers),the more closer the numbers the more closer their meaning is ,that is how the semantic search was implemented here, We also compared all three methods, including Hybrid Search using RRF, to understand how different retrieval methods perform on different types of queries.here hybrid search took both semantic and keyword search results to calculate final rankings of hybrid search(using the ranking formula).

- **Generation:** Section II explains how the retrieved information is passed to the LLM to generate the final answer. In our project, we used Gemini API for generating answers and provided the retrieved chunks as context through a prompt.(the use of hugging face LLM's api was paid ),we sent the results of the particular search results so that the LLM has the necessary nd relevant context w\.r.t to the search type nd query,We also added a response for cases where the answer was not available in the retrieved context, which helped prevent the model from generating unsupported information.in those cases the search results generated its top k chunks anyhow,but the chunks lacked the info or context required to answer the query ,that y it will give the output of "no relevant information found in handbook".this is importance of RAG ,the available context would only make the LLM to answer correctly ,in the absense of the relevant data the query cant be ansered.
