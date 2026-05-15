# Module 06: PersistentVolume & PersistentVolumeClaim

Storage in Kubernetes is managed via PVs and PVCs to ensure data persists even if Pods are deleted.

## Concepts
- **PersistentVolume (PV)**: A piece of storage in the cluster that has been provisioned by an administrator.
- **PersistentVolumeClaim (PVC)**: A request for storage by a user.
- **Access Modes**: ReadWriteOnce, ReadOnlyMany, ReadWriteMany.

## How to use
1. Apply the storage manifest:
   ```bash
   kubectl apply -f k8s/06-storage/storage.yaml
   ```
2. Access the server and write some data:
   ```bash
   kubectl port-forward deployment/k8s-server-storage-demo 5002:5000
   ```
3. Visit `http://localhost:5002/write/K8s_is_awesome`.
4. Check the data: `http://localhost:5002/data`.
5. Delete the pod:
   ```bash
   kubectl delete pod -l app=k8s-server-storage
   ```
6. Wait for a new pod and check `http://localhost:5002/data` again. The data should persist!
