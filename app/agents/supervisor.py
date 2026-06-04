from langchain_core.prompts import ChatPromptTemplate
from app.agents.base import get_llm
from langchain_core.output_parsers import StrOutputParser

def supervisor_node(state):
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are the Supervisor Agent of a Cloud Cost Optimization Platform. "
                   "Given the user's query, decide the next step. "
                   "Options: ['metrics_analysis', 'conversational']. "
                   "If the user asks for optimization, analysis, or a report, route to 'metrics_analysis'. "
                   "If the query is just a general question or conversational, route to 'conversational'. "
                   "Output ONLY the exact string of the next step."),
        ("user", "{query}")
    ])
    chain = prompt | llm | StrOutputParser()
    next_step = chain.invoke({"query": state.get("query", "")}).strip().lower()
    
    if next_step not in ['metrics_analysis', 'conversational']:
        next_step = 'conversational'
        
    return {"next_step": next_step}
