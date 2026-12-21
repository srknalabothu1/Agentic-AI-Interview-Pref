import argparse
import os
from pathlib import Path
from typing import TypedDict

from langchain_core.documents import Document
from langchain_core.language_models import BaseChatModel
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langgraph.graph import END, START, StateGraph


class AgentState(TypedDict):
    question: str
    search_query: str
    documents: list[str]
    score: float
    retries: int
    answer: str


def build_agent(vector_store: InMemoryVectorStore, llm: BaseChatModel):
    def retrieve(state: AgentState):
        results = vector_store.similarity_search_with_score(
            state["search_query"],
            k=5,
        )
        relevance_scores = [
            (doc, (similarity + 1.0) / 2.0)
            for doc, similarity in results
        ]

        return {
            "documents": [
                doc.page_content
                for doc, score in relevance_scores
                if score >= 0.80
            ],
            "score": max(
                (score for _, score in relevance_scores),
                default=0.0,
            ),
        }

    def decide_next_node(state: AgentState):
        if state["documents"]:
            return "generate"

        if state["retries"] < 2:
            return "rewrite"

        return "fallback"

    def rewrite_query(state: AgentState):
        response = llm.invoke(
            "Rewrite this search query while preserving "
            "its original meaning: "
            + state["search_query"]
        )

        return {
            "search_query": response.content,
            "retries": state["retries"] + 1,
        }

    def generate_answer(state: AgentState):
        context = "\n".join(state["documents"])
        response = llm.invoke(
            f"""Answer using the supplied evidence.
If evidence is insufficient, say so.

Question: {state["question"]}

Evidence: {context}
"""
        )

        return {"answer": response.content}

    def fallback(state: AgentState):
        return {"answer": "Insufficient information available."}

    graph = StateGraph(AgentState)
    graph.add_node("retrieve", retrieve)
    graph.add_node("rewrite", rewrite_query)
    graph.add_node("generate", generate_answer)
    graph.add_node("fallback", fallback)

    graph.add_edge(START, "retrieve")
    graph.add_conditional_edges(
        "retrieve",
        decide_next_node,
        {
            "generate": "generate",
            "rewrite": "rewrite",
            "fallback": "fallback",
        },
    )
    graph.add_edge("rewrite", "retrieve")
    graph.add_edge("generate", END)
    graph.add_edge("fallback", END)

    return graph.compile()


def load_codebase(root: Path) -> list[Document]:
    supported_extensions = {".md", ".py", ".txt"}
    excluded_directories = {".git", ".venv", "venv", "__pycache__"}
    documents = []

    for path in sorted(root.rglob("*")):
        relative_path = path.relative_to(root)
        if (
            not path.is_file()
            or path.suffix.lower() not in supported_extensions
            or excluded_directories.intersection(relative_path.parts[:-1])
        ):
            continue

        content = path.read_text(encoding="utf-8")
        if content.strip():
            documents.append(
                Document(
                    page_content=content,
                    metadata={"source": str(relative_path)},
                )
            )

    if not documents:
        raise FileNotFoundError(f"No supported codebase files found in {root}")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
    )
    return splitter.split_documents(documents)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ask a question about this codebase."
    )
    parser.add_argument(
        "question",
        nargs="+",
        help="Question to answer using the codebase",
    )
    args = parser.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("Set the OPENAI_API_KEY environment variable to run this script.")

    codebase = Path(__file__).resolve().parent
    documents = load_codebase(codebase)

    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vector_store = InMemoryVectorStore(embeddings)
    vector_store.add_documents(documents)

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    agent = build_agent(vector_store, llm)

    question = " ".join(args.question)
    result = agent.invoke(
        {
            "question": question,
            "search_query": question,
            "documents": [],
            "score": 0.0,
            "retries": 0,
            "answer": "",
        }
    )
    print(result["answer"])


if __name__ == "__main__":
    main()

#     - Why are you using LangGraph? python3 Agentic_workflow_LangGraph.py
# - Who decides the next node?
# - How do you prevent infinite loops?
# - How would you implement checkpointing?
# - Where would you introduce reranking?
# - How would you validate answer faithfulness?
# - How would you reduce token consumption?