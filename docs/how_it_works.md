# How the Agents Connect to Your Cloud Infrastructure

This project currently uses **simulated data** to demonstrate the AI orchestration workflow. However, in a real-world enterprise production environment, this platform is designed to connect directly to your cloud provider's APIs and telemetry systems.

Here is a step-by-step breakdown of how the agents integrate with real AWS infrastructure.

---

## 1. Data Ingestion (The Telemetry Layer)

Before the AI agents can make decisions, they need access to raw utilization and cost data. 

### Compute & Resource Metrics
Instead of a simulated script, a real deployment would run a background cron job (or an event-driven Lambda function) that pulls data from:
- **AWS CloudWatch**: API calls to `GetMetricData` to pull CPU, Memory, and Network I/O for EC2 instances.
- **Prometheus / Datadog**: If running EKS (Kubernetes), the platform would query the Prometheus API to get pod requests, limits, and actual usage cores.
- **AWS Compute Optimizer**: Pulling pre-calculated rightsizing recommendations via the Boto3 SDK.

### Cost & Billing Data
- **AWS Cost Explorer API**: Used to pull daily/monthly aggregated spend categorized by service, tags, and regions.
- **AWS Cost and Usage Report (CUR)**: For granular, resource-level billing data, the platform would ingest the CUR CSV files from an S3 bucket and load them into the PostgreSQL database.

## 2. Storing the State (The Database Layer)

Once the raw data is pulled from AWS, it is transformed and stored in our PostgreSQL database. This serves as the "State" or "Context" for the agents.

- **`ec2_metrics` table**: Populated directly from CloudWatch `GetMetricData`.
- **`billing_records` table**: Populated directly from Cost Explorer APIs.

## 3. Agent Execution (The AI Layer)

When you click **"Trigger Autonomous Analysis"** in the Streamlit UI, the following happens:

1. **Metrics Agent Queries the DB**: The agent executes SQL queries (or uses a LangChain SQL Toolkit) to find all EC2 instances in the database where `avg_cpu < 15%`. 
2. **Cost Agent Queries the DB**: The agent looks at the billing records to see which services are costing the most.
3. **Synthesis**: The agents do not connect to AWS *live* during the conversation. They read the structured telemetry data we pulled from AWS and stored in our database. They treat the database as the source of truth.

## 4. Autonomous Execution (Optional)

In a fully autonomous setup, the platform could be granted an **IAM Role** with restricted permissions. 
If the Optimization Agent recommends terminating an unattached EBS volume, an **Execution Agent** could use the `boto3` Python library to run:

```python
import boto3
ec2 = boto3.client('ec2')
ec2.delete_volume(VolumeId='vol-1234567890abcdef0')
```
*(Note: This requires strict human-in-the-loop approval workflows for production safety).*

---

## Summary of the Real-World Pipeline

1. **Extract**: `boto3` scripts pull CloudWatch metrics and Cost Explorer billing data.
2. **Load**: Data is inserted into the PostgreSQL `finops` database.
3. **Analyze**: LangGraph AI Agents query the database to detect anomalies.
4. **Recommend**: The AI correlates low usage with high cost and generates a report.
5. **Act**: (Optional) The system uses `boto3` to automatically resize or terminate resources based on agent recommendations.
