import pandas as pd
from sqlalchemy import create_engine
import os
from app.workflows.state import FinOpsState
from app.agents.base import get_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./finops_mock.db")

def cost_intelligence_node(state: FinOpsState):
    engine = create_engine(DATABASE_URL)
    
    query = """
    SELECT service_name, SUM(cost_usd) as total_cost 
    FROM billing_records 
    GROUP BY service_name
    ORDER BY total_cost DESC
    """
    try:
        df = pd.read_sql(query, engine)
        cost_summary = "Cloud Spending by Service:\n" + df.to_string(index=False)
    except Exception as e:
        cost_summary = f"Error querying cost: {e}"
        
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Cost Intelligence Agent. Analyze the following billing data and identify the primary cost drivers."),
        ("user", "{cost_data}")
    ])
    chain = prompt | llm | StrOutputParser()
    analysis = chain.invoke({"cost_data": cost_summary})
    
    return {"cost_data": analysis, "next_step": "optimization_recommendation"}
