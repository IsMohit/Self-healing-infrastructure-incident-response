## Experiment 1: Kubernetes Pod Replacement

**Objective:** Verify that Kubernetes automatically replaces a deleted application Pod.

**Environment:**
- Platform: K3s
- Namespace: self-healing
- Deployment: self-healing-api
- Desired replicas: 2

**Procedure:**
1. Deployed the Flask API with two replicas.
2. Deliberately deleted one application Pod.
3. Observed Kubernetes events and ReplicaSet activity.
4. Verified that Kubernetes created a replacement Pod.

**Observed result:**
- Original Pod: `self-healing-api-6b688d5dd5-5h6nc`
- Replacement Pod: `self-healing-api-6b688d5dd5-6qv5s`
- Final available replicas: 2/2
- Replacement Pod status: Running

**Conclusion:** The Kubernetes Deployment controller and ReplicaSet successfully restored the desired replica count after a Pod was deleted.
