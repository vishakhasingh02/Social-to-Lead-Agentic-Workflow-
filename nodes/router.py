from langgraph.graph import END
from state import AgentState

def router(state: AgentState):
    if state["intent"] == "greeting":
        state["response"] = (
            "Hi there! 👋 I'm AutoStream's assistant. "
            "How can I help you today?"
        )
        return END

    if state["intent"] == "inquiry":
        return "rag"

    if state["intent"] == "high_intent":
        return "lead"

    return END
