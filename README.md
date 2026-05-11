# Kubernetes Training Project

This project is a comprehensive guide to learning Kubernetes using a simple Python client-server application. It covers everything from basic Pods to advanced topics like StatefulSets and Persistent Volumes.

## Project Structure

- `app/`: Source code for the Python applications.
  - `server/`: Flask-based web server.
  - `client/`: Simple script to request data from the server.
- `docker/`: Dockerfiles for building application images.
- `k8s/`: Kubernetes manifests organized by module.
  - `01-pod/`: Basic Pod concepts.
  - `02-replicaset/`: Scaling with ReplicaSets.
  - `03-deployment/`: Deployments and Rolling Upgrades.
  - `04-services/`: Networking with ClusterIP, NodePort, and LoadBalancer.
  - `05-configmap-secret/`: Managing configuration and sensitive data.
  - `06-storage/`: Persistent storage with PV and PVC.
  - `07-statefulset/`: Managing stateful applications.
  - `08-daemonset/`: Running background agents on every node.
  - `09-jobs-cronjobs/`: Batch processing and scheduled tasks.
- `helm-training/`: Creating and packaging Helm charts.

## Prerequisites

- Docker installed.
- `kubectl` installed.
- A Kubernetes cluster (Minikube or Kind is recommended for local training).

## Getting Started

1. **Build the Images**:
   Go to each module's README for specific instructions, but generally:
   ```bash
   docker build -t k8s-server:v1 -f docker/Dockerfile.server .
   docker build -t k8s-client:v1 -f docker/Dockerfile.client .
   ```

2. **Run the Modules**:
   Follow the modules in order (`01` through `09`) to learn K8s step-by-step. Each folder contains its own `README.md` with detailed instructions and concepts.

## Key Learning Objectives

- Understand the lifecycle of a **Container** within a **Pod**.
- Learn how to scale applications using **ReplicaSets**.
- Master zero-downtime updates using **Deployments**.
- Expose your applications internally and externally using **Services**.
- Decouple configuration from code using **ConfigMaps** and **Secrets**.
- Ensure data persistence using **PersistentVolumes**.
- Manage ordered, stable applications with **StatefulSets**.
- Deploy background tasks across the cluster using **DaemonSets**.
- Run batch workloads and scheduled tasks using **Jobs** and **CronJobs**.
- Create, template, and package applications using **Helm**.

# k8s-demo
# k8s-demo
