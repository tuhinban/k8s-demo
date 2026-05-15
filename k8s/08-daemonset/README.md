# Module 08: DaemonSet

A DaemonSet ensures that all (or some) Nodes run a copy of a Pod. As nodes are added to the cluster, Pods are added to them. As nodes are removed from the cluster, those Pods are garbage collected.

## Concepts
- **Node-wide Availability**: Runs exactly one pod per node (by default).
- **Use Cases**: Cluster storage daemons, log collection daemons, node monitoring agents.

## How to use
1. Apply the DaemonSet:
   ```bash
   kubectl apply -f k8s/08-daemonset/daemonset.yaml
   ```
2. Check the pods:
   ```bash
   kubectl get pods -o wide
   ```
   *Note: You will see one pod for every node in your cluster (e.g., if you have a 3-node cluster, you'll see 3 pods).*
3. Add a node (if using a multinode cluster) and observe a new pod being scheduled automatically.
