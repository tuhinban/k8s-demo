# Module 05: ConfigMap & Secret

ConfigMaps and Secrets allow you to decouple configuration artifacts from image content.

## Concepts
- **ConfigMap**: For non-sensitive configuration data.
- **Secret**: For sensitive information like passwords, tokens, or keys (encoded in base64).

## How to use
1. Apply the manifest:
   ```bash
   kubectl apply -f k8s/05-configmap-secret/config-secret.yaml
   ```
2. Port forward to the new pod:
   ```bash
   kubectl port-forward deployment/k8s-server-config-demo 5001:5000
   ```
3. Visit `http://localhost:5001` (shows ConfigMap message) and `http://localhost:5001/secret` (shows Secret password).
