import chainlit as cl
from graph import build_graph

agent = build_graph()

@cl.on_chat_start
async def start():
    cl.user_session.set(
        "state",
        {
            "user_input": "",
            "intent": None,
            "response": None,
            "name": None,
            "email": None,
            "platform": None,
            "history": []
        }
    )

    await cl.Message(
        content="👋 Hi! I'm AutoStream's AI assistant. Ask me about pricing, features, or getting started."
    ).send()

@cl.on_message
async def main(message: cl.Message):
    state = cl.user_session.get("state")

    user_input = message.content
    if state["intent"] == "high_intent":
        last_response = (state.get("response") or "").lower()
        if "name" in last_response:
            state["name"] = user_input
        elif "email" in last_response:
            state["email"] = user_input
        elif "platform" in last_response:
            state["platform"] = user_input
        else:
            state["user_input"] = user_input
    else:
        state["user_input"] = user_input

    # Run agent
    state = agent.invoke(state)

    # Save updated state
    cl.user_session.set("state", state)

    # Respond
    await cl.Message(
        content=state["response"]
    ).send()
