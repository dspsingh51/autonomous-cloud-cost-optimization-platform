from app.workflows.state import FinOpsState
from app.agents.base import get_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import AIMessage

def conversational_node(state: FinOpsState):
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an AI FinOps Assistant. Answer the user's query about cloud cost optimization, best practices, or general FinOps knowledge."),
        ("user", "{query}")
    ])
    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({"query": state.get("query", "")})
    
    return {"messages": [AIMessage(content=response)], "next_step": "end"}
