import os
import random
import datetime
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.datasets.models import Base, EC2Metric, K8sMetric, StorageMetric, BillingRecord

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./finops_mock.db")

def generate_mock_data():
    engine = create_engine(DATABASE_URL)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    
    Session = sessionmaker(bind=engine)
    session = Session()

    print("Generating EC2 Metrics...")
    instances = [f"i-{random.randint(100000000, 999999999)}" for _ in range(50)]
    types = ["t3.micro", "t3.medium", "m5.large", "c5.xlarge", "r5.2xlarge"]
    regions = ["us-east-1", "us-west-2", "eu-central-1"]
    
    now = datetime.datetime.utcnow()
    
    for inst in instances:
        inst_type = random.choice(types)
        region = random.choice(regions)
        # Simulate over-provisioned instance
        is_idle = random.random() < 0.3
        
        for i in range(24 * 7): # 7 days of hourly data
            ts = now - datetime.timedelta(hours=i)
            cpu = random.uniform(1.0, 15.0) if is_idle else random.uniform(20.0, 85.0)
            mem = random.uniform(10.0, 30.0) if is_idle else random.uniform(40.0, 90.0)
            
            record = EC2Metric(
                instance_id=inst,
                instance_type=inst_type,
                region=region,
                timestamp=ts,
                cpu_utilization=cpu,
                memory_utilization=mem,
                network_in_bytes=random.uniform(1000, 1000000),
                network_out_bytes=random.uniform(1000, 1000000),
                is_running=True
            )
            session.add(record)
            
    print("Generating K8s Metrics...")
    clusters = ["prod-cluster-1", "dev-cluster-1"]
    namespaces = ["default", "kube-system", "ml-workloads", "web-frontend"]
    
    for _ in range(100):
        pod = f"pod-{random.randint(1000, 9999)}"
        cluster = random.choice(clusters)
        ns = random.choice(namespaces)
        # Simulate requested vs used mismatch
        req_cpu = random.choice([0.5, 1.0, 2.0, 4.0])
        use_cpu = req_cpu * random.uniform(0.1, 0.9)
        
        for i in range(24 * 7):
            ts = now - datetime.timedelta(hours=i)
            record = K8sMetric(
                cluster_name=cluster,
                node_name=f"node-{random.randint(1, 10)}",
                pod_name=pod,
                namespace=ns,
                timestamp=ts,
                cpu_usage_cores=use_cpu * random.uniform(0.8, 1.2),
                cpu_request_cores=req_cpu,
                memory_usage_bytes=req_cpu * 1e9 * random.uniform(0.2, 0.8),
                memory_request_bytes=req_cpu * 1e9
            )
            session.add(record)
            
    print("Generating Storage Metrics...")
    volumes = [f"vol-{random.randint(100000000, 999999999)}" for _ in range(60)]
    for vol in volumes:
        v_type = random.choice(["gp2", "gp3", "io1"])
        is_unattached = random.random() < 0.15
        size = random.choice([50, 100, 500, 1000])
        
        for i in range(24 * 7):
            ts = now - datetime.timedelta(hours=i)
            iops = 0 if is_unattached else random.uniform(10, 3000)
            
            record = StorageMetric(
                volume_id=vol,
                volume_type=v_type,
                size_gb=size,
                timestamp=ts,
                iops=iops,
                throughput_mbps=iops * 0.25,
                is_attached=not is_unattached
            )
            session.add(record)
            
    print("Generating Billing Records...")
    services = ["AmazonEC2", "AmazonEKS", "AmazonRDS", "AmazonS3"]
    for i in range(30):
        date = now - datetime.timedelta(days=i)
        for svc in services:
            cost = random.uniform(100, 5000)
            if svc == "AmazonEC2": cost *= 2
            
            record = BillingRecord(
                service_name=svc,
                resource_id="*",
                date=date,
                cost_usd=cost,
                description=f"Daily charge for {svc}"
            )
            session.add(record)
            
    session.commit()
    print("Mock data generation complete.")

if __name__ == "__main__":
    generate_mock_data()
