# Module 07: StatefulSet

StatefulSet is used to manage stateful applications. It manages the deployment and scaling of a set of Pods, and provides guarantees about the ordering and uniqueness of these Pods.

## Concepts
- **Stable Hostnames**: Pods have fixed names like `pod-0`, `pod-1`.
- **Stable Storage**: Each pod gets its own persistent volume that follows it if moved.
- **Headless Service**: Used for service discovery of individual pods.

## How to use
1. Apply the StatefulSet:
   ```bash
   kubectl apply -f k8s/07-statefulset/statefulset.yaml
   ```
2. Observe the pod creation order:
   ```bash
   kubectl get pods -w
   ```
3. Check the stable hostnames:
   ```bash
   kubectl exec k8s-server-ss-0 -- hostname
   kubectl exec k8s-server-ss-1 -- hostname
   ```
