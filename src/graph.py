from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_ollama import ChatOllama

from tools import search_documents


llm = ChatOllama(model="llama3.2:1b")


class AgentState(TypedDict):
    question: str
    decision: str
    documents: list
    answer: str
    verification: str
    chat_history: list


def router(state):
    question = state["question"]

    if question.strip() == "":
        return {
            "decision": "empty",
            "answer": "Veuillez poser une question valide."
        }

    return {
        "decision": "retrieve"
    }


def route_decision(state):
    if state["decision"] == "empty":
        return "end"

    return "retrieve"


def retrieve(state):
    docs = search_documents(state["question"])

    return {
        "documents": docs
    }


def generate_answer(state):
    question = state["question"]
    docs = state["documents"]
    history = state["chat_history"]

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
Tu es un assistant juridique marocain spécialisé dans le Code du Travail marocain.

Tu dois répondre uniquement à partir du contexte fourni.
Si l'information n'existe pas dans le contexte, dis que l'information n'est pas disponible dans les documents.

Historique de conversation:
{history}

Contexte:
{context}

Question:
{question}

Réponse claire et concise:
"""

    response = llm.invoke(prompt)

    history.append({
        "question": question,
        "answer": response.content
    })

    return {
        "answer": response.content,
        "chat_history": history
    }


def verify_answer(state):
    question = state["question"]
    answer = state["answer"]
    docs = state["documents"]

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
Tu es un vérificateur de réponses RAG.

Question:
{question}

Contexte:
{context}

Réponse:
{answer}

Vérifie si la réponse est basée sur le contexte et répond à la question.

Réponds uniquement par:
VALIDE
ou
INSUFFISANTE
"""

    response = llm.invoke(prompt)

    return {
        "verification": response.content
    }


graph = StateGraph(AgentState)

graph.add_node("router", router)
graph.add_node("retrieve", retrieve)
graph.add_node("generate_answer", generate_answer)
graph.add_node("verify_answer", verify_answer)

graph.set_entry_point("router")

graph.add_conditional_edges(
    "router",
    route_decision,
    {
        "retrieve": "retrieve",
        "end": END
    }
)

graph.add_edge("retrieve", "generate_answer")
graph.add_edge("generate_answer", "verify_answer")
graph.add_edge("verify_answer", END)

app = graph.compile()