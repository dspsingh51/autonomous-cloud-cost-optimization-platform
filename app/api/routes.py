from fastapi import APIRouter
from pydantic import BaseModel
from app.workflows.graph import build_graph

router = APIRouter()
graph = build_graph()

class QueryRequest(BaseModel):
    query: str

@router.post("/analyze")
async def analyze_query(request: QueryRequest):
    # This invokes the langgraph agent
    initial_state = {"query": request.query, "messages": []}
    result = graph.invoke(initial_state)
    
    # Check if it was conversational or reporting
    if "report" in result and result["report"]:
        return {"type": "report", "content": result["report"]}
    elif "messages" in result and len(result["messages"]) > 0:
        return {"type": "chat", "content": result["messages"][-1].content}
    else:
        return {"type": "error", "content": "No response generated."}
