import json
from langchain_core.prompts import ChatPromptTemplate
from config.llm import get_llm
from config.settings import KNOWLEDGE_BASE
from state import AgentState

llm = get_llm()

def answer_with_rag(state: AgentState):
    kb_text = json.dumps(KNOWLEDGE_BASE, indent=2)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "Answer ONLY using the knowledge base:\n{kb}"),
        ("user", "{input}")
    ])

    result = llm.invoke(
        prompt.format(
            kb=kb_text,
            input=state["user_input"]
        )
    )

    state["response"] = result.content
    return state
