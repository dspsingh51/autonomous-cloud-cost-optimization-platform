from app.workflows.state import FinOpsState
from app.agents.base import get_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def reporting_node(state: FinOpsState):
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Reporting Agent. Create a professional, executive Markdown FinOps summary report combining the metrics, cost data, and optimization recommendations. Use clear headings and bullet points. Sound like a principal cloud architect."),
        ("user", "Metrics:\n{metrics_data}\n\nCost:\n{cost_data}\n\nRecommendations:\n{recommendations}")
    ])
    chain = prompt | llm | StrOutputParser()
    report = chain.invoke({
        "metrics_data": state.get("metrics_data", ""),
        "cost_data": state.get("cost_data", ""),
        "recommendations": state.get("recommendations", "")
    })
    
    return {"report": report, "next_step": "end"}
