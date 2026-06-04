# Architecture Diagrams

## System Architecture

```mermaid
graph TD
    User([User / FinOps Analyst]) -->|Views Dashboard| Streamlit[Streamlit Frontend]
    User -->|Asks Questions| Streamlit
    Streamlit -->|API Requests| FastAPI[FastAPI Backend]
    
    FastAPI --> LangGraph[LangGraph Agent Orchestrator]
    
    LangGraph --> Supervisor[Supervisor Agent]
    
    Supervisor -->|Metrics Analysis| MetricsAgent[Metrics Analysis Agent]
    Supervisor -->|Cost Analysis| CostAgent[Cost Intelligence Agent]
    Supervisor -->|Chat| ChatAgent[Conversational FinOps Agent]
    
    MetricsAgent --> OptAgent[Optimization Agent]
    CostAgent --> OptAgent
    OptAgent --> ReportAgent[Reporting Agent]
    
    MetricsAgent -.->|Queries| DB[(PostgreSQL)]
    CostAgent -.->|Queries| DB
    
    DataSim[Data Simulator Script] -.->|Populates Mock Data| DB
```

## Agent Workflow

```mermaid
stateDiagram-v2
    [*] --> Supervisor
    Supervisor --> MetricsAnalysis: Analyze Resources
    Supervisor --> ConversationalFinOps: Ask Question
    
    MetricsAnalysis --> CostIntelligence: Extracted Metrics
    CostIntelligence --> OptimizationRecommendation: Extracted Costs
    OptimizationRecommendation --> Reporting: Strategies
    Reporting --> [*]: Markdown Report
    
    ConversationalFinOps --> [*]: AI Response
```
