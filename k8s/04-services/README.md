# Module 04: Services

Services enable communication between various components within and outside the cluster.

## Concepts
- **ClusterIP**: Exposes the Service on a cluster-internal IP. This is the default.
- **NodePort**: Exposes the Service on each Node's IP at a static port. Accessible from outside the cluster.
- **LoadBalancer**: Exposes the Service externally using a cloud provider's load balancer.

## How to use
1. Apply the services:
   ```bash
   kubectl apply -f k8s/04-services/services.yaml
   ```
2. Get service details:
   ```bash
   kubectl get svc
   ```
3. Test NodePort (if using minikube):
   ```bash
   minikube service k8s-server-service-nodeport --url
   ```
4. Test LoadBalancer (minikube needs `minikube tunnel` in a separate terminal):
   ```bash
   kubectl get svc k8s-server-service-loadbalancer
   ```
