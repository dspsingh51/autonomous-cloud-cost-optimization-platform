from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, create_engine
from sqlalchemy.orm import declarative_base
import datetime

Base = declarative_base()

class EC2Metric(Base):
    __tablename__ = 'ec2_metrics'
    id = Column(Integer, primary_key=True, autoincrement=True)
    instance_id = Column(String, index=True)
    instance_type = Column(String)
    region = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    cpu_utilization = Column(Float) # Percentage
    memory_utilization = Column(Float) # Percentage
    network_in_bytes = Column(Float)
    network_out_bytes = Column(Float)
    is_running = Column(Boolean, default=True)

class K8sMetric(Base):
    __tablename__ = 'k8s_metrics'
    id = Column(Integer, primary_key=True, autoincrement=True)
    cluster_name = Column(String)
    node_name = Column(String)
    pod_name = Column(String)
    namespace = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    cpu_usage_cores = Column(Float)
    cpu_request_cores = Column(Float)
    memory_usage_bytes = Column(Float)
    memory_request_bytes = Column(Float)

class StorageMetric(Base):
    __tablename__ = 'storage_metrics'
    id = Column(Integer, primary_key=True, autoincrement=True)
    volume_id = Column(String, index=True)
    volume_type = Column(String)
    size_gb = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    iops = Column(Float)
    throughput_mbps = Column(Float)
    is_attached = Column(Boolean, default=True)

class BillingRecord(Base):
    __tablename__ = 'billing_records'
    id = Column(Integer, primary_key=True, autoincrement=True)
    service_name = Column(String)
    resource_id = Column(String)
    date = Column(DateTime)
    cost_usd = Column(Float)
    description = Column(String)
