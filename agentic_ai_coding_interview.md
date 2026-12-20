1.#Interviewer: Given a user query embedding and multiple document embeddings, identify the most relevant document.

[cosine.py](./cosine.py)

2.#Interviewer: Return the top three documents having a similarity score greater than or equal to 0.80.

[top_k.py](./top_k.py)

3.Implement a function that splits a document into chunks of five words with an overlap of two words.

[chunk_with_overlap](./chunk_with_overlap.py)

4.Interviewer: You have three independent tools.
- Jira MCP.
- Figma MCP.
- Repository retrieval.
Each tool takes several seconds. How would you reduce overall execution time?

[multiAI](./multiAI.py)

5.Build a simple Agentic AI workflow using LangGraph
Build a simple Agentic AI workflow using LangGraph
Interviewer: Build a workflow that retrieves documents, validates relevance and generates an answer when sufficient context is available.

[agentic_workflow_LangGraph](./Agentic_workflow_LangGraph.py)

6.Build an AI API using FastAPI and Pydantic
Interviewer: Expose your LangGraph agent through a REST API.

[FastAPI](./FastAPI.py)