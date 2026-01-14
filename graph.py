from langgraph.graph import StateGraph, END
from state import AgentState

from nodes.intent import detect_intent
from nodes.rag import answer_with_rag
from nodes.lead import lead_qualification
from nodes.router import router

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("intent", detect_intent)
    graph.add_node("rag", answer_with_rag)
    graph.add_node("lead", lead_qualification)

    graph.set_entry_point("intent")

    graph.add_conditional_edges(
        "intent",
        router,
        {
            "rag": "rag",
            "lead": "lead",
            END: END
        }
    )


    graph.add_edge("rag", END)
    graph.add_edge("lead", END)

    return graph.compile()
