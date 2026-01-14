from state import AgentState
from tools.lead_capture import mock_lead_capture

def lead_qualification(state: AgentState):
    if not state.get("name"):
        state["response"] = "Great! May I have your name?"
        return state

    if not state.get("email"):
        state["response"] = "Thanks! Please share your email address."
        return state

    if not state.get("platform"):
        state["response"] = (
            "Which platform do you create content on? "
            "(YouTube, Instagram, etc.)"
        )
        return state

    mock_lead_capture(
        state["name"],
        state["email"],
        state["platform"]
    )

    state["response"] = "You're all set! 🎉 Our team will contact you shortly."
    return state
