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

## Experiment 2: Centralized Kubernetes Logging

**Objective:** Verify that Grafana Alloy collects Kubernetes container
logs, forwards them to Loki, and makes them available through Grafana.

**Environment:**
- Platform: K3s
- Logging collector: Grafana Alloy v1.22.0
- Loki: 3.6.11
- Loki Helm chart: 7.7.0
- Alloy Helm chart: 1.16.0
- Namespace: monitoring

**Procedure:**
1. Deployed Loki using Helm in SingleBinary mode.
2. Configured persistent storage using a 10Gi PVC.
3. Deployed Grafana Alloy as a DaemonSet.
4. Configured Kubernetes Pod discovery and log streaming.
5. Configured Alloy to forward logs to Loki.
6. Generated application requests, including intentional HTTP 500 errors.
7. Queried Loki to verify log delivery.
8. Added Kubernetes namespace, Pod, and container labels.
9. Queried logs using Grafana Explore.

**Observed result:**
- Loki Pod: Running.
- Alloy DaemonSet: 1/1 Ready.
- Loki readiness endpoint: Returned `ready`.
- Loki push requests: Successful HTTP 204 responses.
- Application INFO logs: Received and queryable.
- Application ERROR logs: Received and queryable.
- Kubernetes metadata labels: Verified.
- Grafana Explore: Successfully displayed application logs.

**Conclusion:** Grafana Alloy successfully collected Kubernetes container
logs and forwarded them to Loki. Log entries were searchable through
Grafana using Kubernetes metadata labels and LogQL.

## Experiment 3: Grafana Logging Dashboard

**Objective:** Build and verify a Grafana dashboard for centralized
Kubernetes and application log monitoring.

**Dashboard:** Logging & Observability

**Panels implemented:**
1. Total Log Volume
2. Logs by Severity
3. Application Errors Over Time
4. Log Volume by Namespace
5. Application Logs
6. Live Kubernetes Log Stream

**Verification:**
- Generated successful application requests.
- Generated intentional HTTP 500 errors.
- Verified INFO and ERROR severity aggregation.
- Verified error counts over time.
- Verified namespace-wise log counts.
- Verified application log entries.
- Verified incoming Kubernetes logs in the live log panel.

**Conclusion:** All six logging dashboard panels were configured and
verified using Loki as the Grafana data source.
