from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
from backend.langchain_agent.llm_config import get_llm
from backend.langchain_agent.tools import eligibility_tool

# Store session histories
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


def get_agent():

    llm = get_llm()

    # Prompt Template
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a government scheme eligibility assistant."),
        ("human", "{input}")
    ])

    # Tool Wrapper (manual routing)
    def tool_router(input_text):
        if "scheme" in input_text.lower() or "eligible" in input_text.lower():
            return eligibility_tool.invoke(input_text)
        return input_text

    tool_node = RunnableLambda(lambda x: tool_router(x["input"]))

    # LCEL chain
    chain = prompt | llm

    # Add memory
    chain_with_memory = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="input",
        history_messages_key="chat_history",
    )

    return chain_with_memory