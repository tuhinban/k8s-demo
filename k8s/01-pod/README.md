# Module 01: Pods

A Pod is the smallest deployable unit in Kubernetes. It represents a single instance of a running process in your cluster.

## Concepts
- **Containers**: A Pod can have one or more containers (tightly coupled).
- **Labels**: Used to identify and group Pods.

## How to use
1. Build the image:
   ```bash
   docker build -t k8s-server:v1 -f docker/Dockerfile.server .
   ```
2. (Optional) Load image into minikube:
   ```bash
   minikube image load k8s-server:v1
   ```
3. Apply the pod:
   ```bash
   kubectl apply -f k8s/01-pod/server-pod.yaml
   ```
4. Check the pod status:
   ```bash
   kubectl get pods
   ```
5. Access the pod (Port Forwarding):
   ```bash
   kubectl port-forward k8s-server-pod 5000:5000
   ```
6. Visit `http://localhost:5000` in your browser.
