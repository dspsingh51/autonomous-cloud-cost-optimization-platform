from app.workflows.state import FinOpsState
from app.agents.base import get_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def optimization_node(state: FinOpsState):
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an Optimization Recommendation Agent. Given the metrics analysis and cost intelligence, generate actionable optimization strategies. Recommend specific resizing, scaling, or cleanup actions and explain WHY resources are wasteful. Estimate potential savings if possible."),
        ("user", "Metrics Analysis:\n{metrics_data}\n\nCost Intelligence:\n{cost_data}")
    ])
    chain = prompt | llm | StrOutputParser()
    recommendations = chain.invoke({
        "metrics_data": state.get("metrics_data", ""),
        "cost_data": state.get("cost_data", "")
    })
    
    return {"recommendations": recommendations, "next_step": "reporting"}
