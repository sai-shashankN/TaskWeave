from typing import List
from langchain.agents import initialize_agent, AgentType
from langchain_core.prompts import ChatPromptTemplate
from .core import llm
from .tools import get_tools

SYSTEM = (
    "You are TaskWeave, an orchestration agent. "
    "Break user goals into small safe steps. Prefer calling tools over guessing. "
    "Only summarize file contents after successfully reading them via tools. "
    "If a file path does not exist, say so and ask the user to provide a valid path. "
    "Return a concise final answer with bullet points and include which tools were used."
)

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    ("human", "{input}"),
])


def build_agent():
    tools = get_tools()
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.OPENAI_FUNCTIONS,
        verbose=False,
        max_iterations=6,
        early_stopping_method="generate",
    )
    return agent