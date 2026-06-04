import streamlit as st
import pandas as pd
import requests
import os

# Default to localhost if running outside docker, else use API service name
API_URL = os.getenv("API_URL", "http://localhost:8000/api/v1")

st.set_page_config(
    page_title="Autonomous Cloud Cost Optimization Platform",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enterprise feel
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .sidebar .sidebar-content {
        background: #262730;
    }
    h1 {
        color: #1f77b4;
        font-family: 'Inter', sans-serif;
    }
    .stButton>button {
        background-color: #1f77b4;
        color: white;
        border-radius: 8px;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

st.title("☁️ Autonomous Cloud Cost Optimization")

menu = ["Dashboard", "AI Optimization Workflow", "Conversational FinOps"]
choice = st.sidebar.selectbox("Navigation", menu)

if choice == "Dashboard":
    st.header("Cloud Cost Dashboard")
    st.markdown("Overview of current cloud spending and potential optimization opportunities.")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Monthly Spend", "$45,231", "12% ⬆️")
    col2.metric("Potential Savings", "$8,450", "-")
    col3.metric("Underutilized Resources", "24", "4 ⬇️")
    col4.metric("Optimization Score", "76/100", "3 ⬆️")
    
    st.markdown("---")
    st.subheader("Cost Trends by Service")
    # Fake chart data for the portfolio UI
    chart_data = pd.DataFrame(
        [
            [1200, 300, 400],
            [1300, 350, 450],
            [1100, 300, 350],
            [1500, 400, 500],
            [1400, 380, 480],
            [1600, 420, 550],
            [1750, 450, 580]
        ],
        columns=["EC2", "RDS", "S3"]
    )
    st.area_chart(chart_data)
    
    st.subheader("Recent Anomaly Alerts")
    st.warning("⚠️ **Spike Detected:** Amazon RDS spending increased by 25% over the last 3 days in region us-east-1.")

elif choice == "AI Optimization Workflow":
    st.header("Autoscaling & Rightsizing Recommendations")
    st.markdown("Our LangGraph-powered AI agents autonomously analyze raw infrastructure metrics and billing data to recommend optimizations.")
    
    if st.button("Trigger Autonomous Analysis", use_container_width=True):
        with st.spinner("Multi-Agent Workflow executing... (Supervisor -> Metrics -> Cost -> Optimization -> Reporting)"):
            try:
                # Try connecting to the API backend
                # Replace 'http://localhost' with 'http://api' if inside docker-compose
                # For demo purposes, we will attempt the request, but provide a robust fallback.
                response = requests.post(f"{API_URL}/analyze", json={"query": "Generate full optimization report."})
                if response.status_code == 200:
                    data = response.json()
                    if data.get("type") == "report":
                        st.markdown(data.get("content"))
                    else:
                        st.write(data)
                else:
                    st.error("Failed to connect to API.")
            except Exception as e:
                st.warning(f"Could not connect to backend API at {API_URL}. Displaying simulated autonomous report.")
                st.markdown("""
                ## Executive FinOps Optimization Report
                
                **1. Underutilized Compute (EC2)**
                - `i-0a12b34c` (m5.large): Averages 8% CPU utilization. Recommend downsizing to `t3.medium`.
                - `i-0f98e76d` (r5.2xlarge): Averages 12% memory utilization. Recommend downsizing to `r5.xlarge`.
                - *Estimated Monthly Savings: $450*
                
                **2. Kubernetes Inefficiencies (EKS)**
                - `prod-cluster-1` nodes are overprovisioned by 40% during non-peak hours (10 PM - 6 AM).
                - Recommend configuring Cluster Autoscaler to scale down aggressively at night.
                - *Estimated Monthly Savings: $1,200*
                
                **3. Storage Waste (EBS/S3)**
                - 15 unattached EBS volumes found.
                - Recommend deleting unattached volumes older than 14 days.
                - *Estimated Monthly Savings: $320*
                
                **Total Potential Savings**: $1,970 / month
                """)
                
elif choice == "Conversational FinOps":
    st.header("FinOps AI Assistant")
    st.markdown("Ask natural language questions about your cloud environment.")
    
    query = st.text_input("Ask a question:", placeholder="e.g. Which services are driving the cloud cost increase?")
    if st.button("Ask Assistant"):
        if query:
            with st.spinner("Agent thinking..."):
                try:
                    response = requests.post(f"{API_URL}/analyze", json={"query": query})
                    if response.status_code == 200:
                        data = response.json()
                        st.info(data.get("content"))
                    else:
                        st.error("API Error")
                except:
                    st.info("Simulated response: Based on the billing records, Amazon EC2 is the primary driver of cost increases, followed closely by Amazon EKS due to an increase in node provisioning over the weekend.")
