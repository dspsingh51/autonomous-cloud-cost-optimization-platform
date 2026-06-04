import pandas as pd
from sqlalchemy import create_engine
import os
from app.workflows.state import FinOpsState
from app.agents.base import get_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./finops_mock.db")

def metrics_analysis_node(state: FinOpsState):
    engine = create_engine(DATABASE_URL)
    
    query = """
    SELECT instance_id, instance_type, AVG(cpu_utilization) as avg_cpu, AVG(memory_utilization) as avg_mem 
    FROM ec2_metrics 
    GROUP BY instance_id, instance_type
    HAVING AVG(cpu_utilization) < 15
    """
    try:
        df = pd.read_sql(query, engine)
        metrics_summary = "Underutilized EC2 Instances (Avg CPU < 15%):\n" + df.to_string(index=False)
    except Exception as e:
        metrics_summary = f"Error querying metrics: {e}"
        
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Cloud Metrics Analysis Agent. Analyze the following raw metrics and summarize the key inefficiencies."),
        ("user", "{metrics}")
    ])
    chain = prompt | llm | StrOutputParser()
    analysis = chain.invoke({"metrics": metrics_summary})
    
    return {"metrics_data": analysis, "next_step": "cost_intelligence"}
