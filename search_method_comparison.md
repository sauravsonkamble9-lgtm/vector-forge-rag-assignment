## COMPARISON TABLE

| Question | Keyword result | Semantic result | Hybrid result | Winner | One-line reason |
|---|---|---|---|---|---|
| Q1 – form-12B | Bad | Bad | Bad | Tie | Form-12B is not mentioned in the handbook. All three methods retrieved unrelated chunks.other forms are mentioned but not 12B |
| Q2 – Missing a test due to illness | Okay | Good | Good | Semantic / Hybrid | Semantic and Hybrid rank the relevant chunk about supporting documents and a possible make-up exam higher. |
| Q3 – Medical condonation | Okay | Okay | Okay | Tie | All methods retrieve a related paragraph,but it does not properly explain medical condonation or why it is required. |
| Q4 – Hostel curfew | Bad | Good | Okay | Semantic | Semantic search retrieves the chunk containing the hostel entry-time rule, while keyword retrieves irrelevant info chunks and Hybrid ranks the relevant chunk lower due to the keyword chuks. |

## COMPARISONS

After implementing and comparing results of the 3 types of searches(semantic search,keyword search, hybrid search) on the given 4 query questions, the observations were as:

1. Exact match question: all the search methods retrieved the relevant chunks for that query and gave chunks containing info about the forms, but form 12B was missing in the handbook, yet the search retrieved chunks containing info about the academic Forms not necessarily 12B ,here we observed that even if the exact information is unavailable in the handbook, the search still gave similar but unrelated information.

2. Conceptual query(meaning based): Here the semantic and hybrid search ranked chunk 30 as first for the query (about missing exam ),the chunk 30 contained the information of the make-up exams. Semantic search retrieval was useful because the question didn’t mention the exact wordings but the meaning was the same knowing about make up exams.

3. Mixed query: Here all the 3 search methods ranked chunk 30 as first for the question. This indicates that the relevant information was a good mix of both exact wordings and meaning based context, thats why all the search results ranked the same information chunk as first.

4. Direct factual query: Here semantic search ranked chunk 58 as 1st ,which had the hostel entry time rule. Keyword search didn’t put this relevant chunk 58 in its top 3 due to lack of the specific wordings match in the query and the chunks, this resulted in chunk 58 being ranked 3rd in the hybrid search because the keyword search score made the total RRF score lower.This shows that semantic search can sometimes give better results overall in comparison to other 2 search methods.

So we can say by this observation that Keyword search is useful when the query question has the exact specific terms that are also in the handbook.

Semantic search is useful for questions involving concept or meaning behind the query ,as in the query’s meaning would eventually find relevant data in the handbook.

Hybrid search is good because it combines the rankings of the chunks given in the top 3 of both semantic and keyword search, by combining the scores it gives final ranking based on the RRF values which take in account both the semantic and keyword search results.but this always doesn’t produce the best results, sometimes the search method can give better and more relevant information based on the information in the query and the information in the handbook/data.

In Total no specific search method performed good for all the queries consistently.