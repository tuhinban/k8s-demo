# Module 02: ReplicaSet

A ReplicaSet's purpose is to maintain a stable set of replica Pods running at any given time.

## Concepts
- **Replicas**: Specifies how many copies of the Pod should be running.
- **Selector**: How the ReplicaSet identifies which Pods it should manage.
- **Self-healing**: If a Pod dies, the ReplicaSet creates a new one.

## How to use
1. Apply the ReplicaSet:
   ```bash
   kubectl apply -f k8s/02-replicaset/server-rs.yaml
   ```
2. Check the pods:
   ```bash
   kubectl get pods
   ```
3. Try deleting a pod and see it get recreated:
   ```bash
   kubectl delete pod <pod-name>
   kubectl get pods
   ```
