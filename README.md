
# Distributed Object Storage System

A portfolio project inspired by cloud storage infrastructure teams.

Features:
- File upload/download APIs
- Metadata tracking
- Replication across storage nodes
- Health checks
- Prometheus metrics
- Docker support
- Kubernetes manifests

#Architecture


Client
  │
  ▼

API Gateway

  │
  ▼

Metadata Service

  │
  ▼

Storage Nodes
 ├── Node A
 ├── Node B
 ├── Node C
