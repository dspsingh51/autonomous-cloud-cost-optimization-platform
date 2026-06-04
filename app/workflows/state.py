from typing import TypedDict, List, Annotated
from langchain_core.messages import BaseMessage
import operator

class FinOpsState(TypedDict):
    messages: Annotated[List[BaseMessage], operator.add]
    query: str
    metrics_data: str
    cost_data: str
    recommendations: str
    report: str
    next_step: str
