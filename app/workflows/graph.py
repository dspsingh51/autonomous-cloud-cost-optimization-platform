from langgraph.graph import StateGraph, END
from app.workflows.state import FinOpsState
from app.agents.supervisor import supervisor_node
from app.agents.metrics_analysis import metrics_analysis_node
from app.agents.cost_intelligence import cost_intelligence_node
from app.agents.optimization import optimization_node
from app.agents.reporting import reporting_node
from app.agents.conversational import conversational_node

def build_graph():
    workflow = StateGraph(FinOpsState)
    
    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("metrics_analysis", metrics_analysis_node)
    workflow.add_node("cost_intelligence", cost_intelligence_node)
    workflow.add_node("optimization", optimization_node)
    workflow.add_node("reporting", reporting_node)
    workflow.add_node("conversational", conversational_node)
    
    workflow.set_entry_point("supervisor")
    
    def route(state):
        return state.get("next_step", "end")
        
    workflow.add_conditional_edges(
        "supervisor",
        route,
        {
            "metrics_analysis": "metrics_analysis",
            "conversational": "conversational",
            "end": END
        }
    )
    
    workflow.add_edge("metrics_analysis", "cost_intelligence")
    workflow.add_edge("cost_intelligence", "optimization")
    workflow.add_edge("optimization", "reporting")
    workflow.add_edge("reporting", END)
    workflow.add_edge("conversational", END)
    
    return workflow.compile()
