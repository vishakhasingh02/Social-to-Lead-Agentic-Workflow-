from langchain_core.prompts import ChatPromptTemplate
from config.llm import get_llm
from state import AgentState

llm = get_llm()

def detect_intent(state: AgentState):
    prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an intent classifier for a SaaS sales assistant.

Classify the user's message into EXACTLY ONE of the following:

- greeting: casual hello or small talk
- inquiry: asking about features, pricing, plans, policies
- high_intent: user clearly wants to sign up, try, start, or use the product
  Examples:
  - "I want to try the Pro plan"
  - "Sign me up"
  - "I want to start using this"
  - "How do I get started?"

Return ONLY one word:
greeting OR inquiry OR high_intent
"""
    ),
    ("user", "{input}")
])


    result = llm.invoke(prompt.format(input=state["user_input"]))
    intent = result.content.strip().lower()

    if intent not in ["greeting", "inquiry", "high_intent"]:
        intent = "inquiry"

    state["intent"] = intent
    return state
