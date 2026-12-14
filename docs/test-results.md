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

## Experiment 4: Prometheus Alerting and Alertmanager Webhook Notifications

**Objective:** Verify that custom Prometheus alert rules detect application and
Kubernetes issues, and that Alertmanager delivers firing and resolved
notifications to a webhook receiver.

**Environment:**
- Platform: K3s
- Monitoring namespace: monitoring
- Application namespace: self-healing
- Alert evaluation interval: 30 seconds
- PrometheusRule: self-healing-alerts
- AlertmanagerConfig: self-healing-alertmanager
- Webhook receiver: alertmanager-test-receiver

**Alert rules implemented:**
1. SelfHealingAPIUnavailable — detects an unavailable application target.
2. SelfHealingAPIHighErrorRate — detects an HTTP error rate above 5%.
3. SelfHealingDeploymentReplicasMismatch — detects fewer available replicas
   than desired.
4. SelfHealingContainerRestarting — detects at least two container restarts
   within 10 minutes.
5. KubernetesNodeNotReady — detects a Kubernetes node that is not Ready.

**Procedure:**
1. Created a PrometheusRule containing five custom alert rules.
2. Validated the PrometheusRule using Kubernetes server-side dry-run.
3. Verified that Prometheus loaded the rules and reported healthy evaluation.
4. Triggered intentional HTTP 500 errors against the Flask application.
5. Verified that SelfHealingAPIHighErrorRate entered the FIRING state.
6. Configured Alertmanager to route notifications to a Kubernetes webhook
   receiver.
7. Verified that the receiver accepted the firing notification.
8. Stopped generating errors and allowed the alert to recover.
9. Verified that Alertmanager delivered the resolved notification.

**Observed result:**
- PrometheusRule: Successfully loaded and validated.
- Custom alert rules: Five configured.
- High HTTP error-rate alert: FIRING state verified.
- Container restart alert: FIRING state verified during the restart experiment.
- AlertmanagerConfig: Successfully loaded.
- Webhook receiver Deployment: 1/1 available.
- Firing notification: Successfully delivered; HTTP 200.
- Resolved notification: Successfully delivered; HTTP 200.
- Namespace label: Verified as monitoring in notification payloads.
- Resolved notification reason: all alerts resolved.

**Troubleshooting observation:**

Initially, Alertmanager did not deliver notifications because the alert
labels did not match the namespace matcher associated with the
AlertmanagerConfig route. Adding the namespace: monitoring label to all
five alert rules corrected the routing issue. Subsequent firing and
resolved notifications were successfully delivered.

The Kubernetes node readiness alert was also validated using a synthetic
test expression rather than deliberately making the single-node K3s
control-plane node NotReady.

**Conclusion:** Prometheus successfully evaluated the custom alert rules,
and Alertmanager successfully delivered both firing and resolved webhook
notifications. The end-to-end alert notification pipeline was verified.
