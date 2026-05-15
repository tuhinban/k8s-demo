# Module 03: Deployment & Rolling Upgrades

Deployments provide declarative updates for Pods and ReplicaSets. This is the recommended way to manage applications.

## Concepts
- **Declarative**: You describe the desired state, and the Deployment controller changes the actual state to the desired state.
- **Rolling Update**: Replaces old Pods with new ones gradually, ensuring zero downtime.
- **Rollback**: Easily go back to a previous version if something goes wrong.

## How to use
1. Build both images:
   ```bash
   docker build -t k8s-server:v1 -f docker/Dockerfile.server .
   docker build -t k8s-client:v1 -f docker/Dockerfile.client .
   ```
2. Apply the deployment:
   ```bash
   kubectl apply -f k8s/03-deployment/deployments.yaml
   ```
3. Observe rolling update (change image to v2 in `deployments.yaml` and re-apply):
   ```bash
   kubectl apply -f k8s/03-deployment/deployments.yaml
   kubectl rollout status deployment/k8s-server-deployment
   ```
4. Rollback:
   ```bash
   kubectl rollout undo deployment/k8s-server-deployment
   ```
