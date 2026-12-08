from agentic_ai.rag import Document, SimpleRetriever, build_context


docs = [
    Document("An AI agent observes its environment and takes actions to reach a goal.", "agents.txt"),
    Document("RAG retrieves relevant external knowledge before language model generation.", "rag.txt"),
    Document("Tool calling allows a model to request execution of external functions.", "tools.txt"),
]
retriever = SimpleRetriever(docs)

if __name__ == "__main__":
    print(build_context("How does retrieval augmented generation work?", retriever))
