# ☁️ Autonomous Cloud Cost Optimization Platform

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-0.0.24-orange.svg)

**An enterprise-grade AI-powered FinOps platform that monitors cloud infrastructure utilization and autonomously generates intelligent cost optimization recommendations using a multi-agent AI architecture.**

---

## 📖 Overview

As cloud environments grow, identifying waste across thousands of EC2 instances, Kubernetes clusters, and EBS volumes becomes impossible for human analysts. The **Autonomous Cloud Cost Optimization Platform** leverages Large Language Models (LLMs) orchestrated via **LangGraph** to autonomously act as a virtual FinOps team. 

The platform simulates analyzing telemetry and billing data, detecting inefficiencies, and generating executive reports and recommendations.

### Key Capabilities:
- **Multi-Agent Orchestration**: Specialized agents for metrics analysis, cost intelligence, optimization, and reporting.
- **Data Simulation**: Generates realistic enterprise telemetry (EC2 CPU/RAM, EKS requests/limits, S3/EBS IOPS) and billing records.
- **Executive FinOps Dashboard**: Streamlit-based UI for visualizing costs and interacting with the AI agents.
- **Conversational FinOps**: Natural language query interface to ask questions about cloud spend.

## 🏗️ System Architecture

The platform follows a modern AI microservices architecture:

1. **Frontend**: Streamlit Dashboard for data visualization and AI interaction.
2. **Backend**: FastAPI providing REST endpoints to trigger asynchronous LangGraph workflows.
3. **AI Orchestration**: LangGraph managing a stateful graph of LLM agents (Supervisor, Metrics, Cost, Optimization, Reporting).
4. **Data Layer**: PostgreSQL containing mock enterprise telemetry.

See the detailed diagrams in [`docs/architecture/system_architecture.md`](docs/architecture/system_architecture.md).

## 🧠 AI Agent Workflow (LangGraph)

The core engine is a LangGraph state machine:

1. **Supervisor Agent**: Parses user intent and routes the query.
2. **Metrics Analysis Agent**: Scans database for underutilized compute (e.g., CPU < 15%) or overprovisioned K8s nodes.
3. **Cost Intelligence Agent**: Analyzes billing records to identify primary cost drivers and anomalies.
4. **Optimization Agent**: Correlates metrics with cost to generate rightsizing and termination strategies.
5. **Reporting Agent**: Formats findings into a professional Markdown/PDF FinOps report.

## 🚀 Getting Started

### Prerequisites
- Docker & Docker Compose
- An OpenAI API Key OR a Google Gemini API Key

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/autonomous-cloud-cost-optimization-platform.git
   cd autonomous-cloud-cost-optimization-platform
   ```

2. **Configure Environment:**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY or GOOGLE_API_KEY
   ```

3. **Deploy with Docker Compose:**
   ```bash
   docker-compose up --build -d
   ```

4. **Generate Mock Enterprise Data:**
   ```bash
   docker-compose exec api python -m app.datasets.simulate
   ```

5. **Access the Platform:**
   - Frontend Dashboard: `http://localhost:8501`
   - FastAPI Swagger Docs: `http://localhost:8000/docs`

## 💡 Example Scenarios

- **Scenario 1:** The user clicks "Trigger Autonomous Analysis". The LangGraph workflow scans the simulated data, identifies 3 underutilized EC2 instances and overprovisioned EKS namespaces, and suggests $1,970 in monthly savings.
- **Scenario 2:** The user asks the Conversational Assistant: *"Why did our AWS bill spike last weekend?"*. The agent queries the billing database and explains that RDS provisioning increased.

## 🔭 Enterprise Scalability Considerations

- **Observability**: Integrate with **LangSmith** for deep tracing of agent reasoning and token usage monitoring. Set `LANGCHAIN_TRACING_V2=true` in your `.env`.
- **Database Backend**: The mock data layer currently uses SQLAlchemy. In production, this would connect to Datadog/Prometheus APIs and AWS Cost Explorer / CUR data.
- **Security**: The backend can easily integrate OAuth2 for role-based access control (RBAC).

## 📄 License

This project is licensed under the MIT License.
