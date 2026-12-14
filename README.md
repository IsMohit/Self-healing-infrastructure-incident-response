# Self-Healing Infrastructure & Incident Response Platform

A hands-on Kubernetes reliability and observability project built using **K3s, Docker, Prometheus, Grafana, Loki, Grafana Alloy, and Alertmanager**, with **Ansible-based incident response planned for the next milestone**.


**Current milestone: Phase 1 — Monitoring, Observability & Alerting completed.**

---

## Project Objectives

- Deploy a containerized Flask application on a Kubernetes cluster.
- Monitor application health, performance, and infrastructure metrics.
- Build Grafana dashboards for application and Kubernetes observability.
- Centralize Kubernetes logs using Grafana Alloy and Loki.
- Configure Prometheus alert rules for application and infrastructure failures.
- Route alerts through Alertmanager and verify webhook notifications.
- Develop controlled incident-response workflows using Ansible.
- Test failure scenarios and document recovery results.

## Technology Stack

| Area | Technologies |
|---|---|
| Operating System | Ubuntu Linux |
| Containerization | Docker |
| Container Orchestration | K3s, Kubernetes, kubectl |
| Application | Python, Flask, Gunicorn |
| Monitoring | Prometheus, Node Exporter, kube-state-metrics |
| Visualization | Grafana |
| Centralized Logging | Grafana Loki, Grafana Alloy |
| Alerting | Prometheus Alert Rules, Alertmanager |
| Automation (planned) | Ansible |
| Version Control | Git, GitHub |

## Architecture Overview

The project runs on a single-node K3s cluster inside an Ubuntu VMware virtual machine.

### Application Layer
A containerized Flask application exposes:
- Application endpoints
- Health and readiness checks
- Prometheus metrics
- Intentional error and workload-generation endpoints for testing

### Monitoring Layer
Prometheus collects:
- Application request and error metrics
- Kubernetes workload metrics
- Container restart information
- Node health and infrastructure metrics

### Visualization Layer
Grafana provides four dashboards:

1. Application Monitoring
2. Node & Infrastructure Monitoring
3. Logging & Observability
4. Kubernetes Workload & Health Monitoring

### Logging Layer
Grafana Alloy collects Kubernetes container logs and forwards them to Loki, where logs can be queried and explored through Grafana.

### Alerting Layer
Five custom Prometheus alert rules cover:

| Alert | Purpose |
|---|---|
| `SelfHealingAPIUnavailable` | Detects an unavailable application monitoring target |
| `SelfHealingAPIHighErrorRate` | Detects elevated application HTTP error rates |
| `SelfHealingDeploymentReplicasMismatch` | Detects unavailable Deployment replicas |
| `SelfHealingContainerRestarting` | Detects frequent container restarts |
| `KubernetesNodeNotReady` | Detects Kubernetes node readiness problems |

Alertmanager routes notifications to a test webhook receiver.

Both firing and resolved webhook notifications have been verified successfully.

**Note:** The current webhook receiver is for testing and notification validation. It is not the secured production incident-response endpoint.

## Recovery Strategy

The planned platform uses two recovery layers:

**1. Kubernetes-native recovery**

Kubernetes handles basic workload recovery through:
- Pod replacement
- Container restarts
- Liveness and readiness probes
- Deployment replica management

**2. Automated incident response**

The next development milestone will introduce:
- A secured incident-response webhook
- Alert validation and filtering
- Restricted remediation actions
- Ansible playbooks
- Kubernetes Deployment rollback
- Incident diagnostics and recovery verification

These automated remediation capabilities are not yet implemented.

## Project Status

### Phase 1 — Monitoring, Observability & Alerting

- [x] Environment assessment
- [x] Local project workspace
- [x] K3s infrastructure installation
- [x] Flask application development
- [x] Docker containerization
- [x] Kubernetes application deployment
- [x] Application health probes
- [x] Prometheus monitoring
- [x] Grafana dashboards
- [x] Centralized logging with Loki and Alloy
- [x] Custom Prometheus alert rules
- [x] Alertmanager configuration
- [x] Firing and resolved webhook notification testing
- [x] Documentation of experiments and results

### Phase 2 — Incident Response Automation

- [ ] Secure incident-response webhook
- [ ] Alert validation and filtering
- [ ] Ansible integration
- [ ] Controlled Kubernetes remediation
- [ ] Deployment rollback automation
- [ ] Incident diagnostics and recovery verification

### Phase 3 — Self-Healing Reliability

- [ ] Advanced failure simulations
- [ ] End-to-end automated recovery workflows
- [ ] Recovery validation and testing
- [ ] Incident reporting and documentation
- [ ] Final demonstration

## Running Environment

The current implementation uses:

- Ubuntu Linux virtual machine
- VMware virtualization
- Single-node K3s Kubernetes cluster
- Local container images
- Kubernetes local-path persistent storage

The project is designed to run locally without requiring continuously running paid cloud infrastructure.

## Repository Structure

```text
.
├── app/
├── kubernetes/
│   ├── app/
│   └── monitoring/
├── helm/
│   ├── kube-prometheus-stack/
│   ├── loki/
│   └── alloy/
├── monitoring/
│   ├── alerts/
│   ├── dashboards/
│   └── prometheus/
├── logging/
│   └── alloy/
├── incident-response/
│   └── webhook/
├── ansible/
├── scripts/
├── docs/
├── screenshots/
└── README.md
```

## Grafana Dashboard Previews

The following dashboards provide visibility into application performance, infrastructure health, Kubernetes workloads, and centralized logs.

### 1. Application Monitoring

![Application Monitoring](screenshots/dashboards/application-monitoring.png)

### 2. Node & Infrastructure Monitoring

![Node Infrastructure - Part 1](screenshots/dashboards/node-infrastructure-1.png)

![Node Infrastructure - Part 2](screenshots/dashboards/node-infrastructure-2.png)

### 3. Logging & Observability

![Logging and Observability](screenshots/dashboards/logging-observability.png)

### 4. Kubernetes Workload & Health

![Kubernetes Workload Health - Part 1](screenshots/dashboards/kubernetes-workload-health-1.png)

![Kubernetes Workload Health - Part 2](screenshots/dashboards/kubernetes-workload-health-2.png)

## Implementation Evidence

Screenshots documenting the deployed application, monitoring configuration, and alerting workflow.

### Prometheus Monitoring

![Prometheus Targets - Part 1](screenshots/implementation/prometheus-targets-1.png)

![Prometheus Targets - Part 2](screenshots/implementation/prometheus-targets-2.png)

![Prometheus Targets - Part 3](screenshots/implementation/prometheus-targets-3.png)

### Prometheus Alert Rules

![Prometheus Alert Rules - Part 1](screenshots/implementation/prometheus-alert-rules-1.png)

![Prometheus Alert Rules - Part 2](screenshots/implementation/prometheus-alert-rules-2.png)

### Alertmanager Notifications

![Alertmanager Firing and Resolved Notifications](screenshots/implementation/alertmanager-webhook-notifications.png)

### Kubernetes Application Deployment

![Kubernetes Application Workloads](screenshots/implementation/kubernetes-application-workloads.png)

### Application Health Checks

![Application Health Checks](screenshots/implementation/application-health-checks.png)


## Testing and Documentation

Implementation experiments and their observed results are documented in:

- `docs/architecture.md`
- `docs/test-results.md`

The test documentation includes Kubernetes workload recovery, centralized logging, Grafana dashboards, and Prometheus/Alertmanager notification testing.

## Security Considerations

- Do not commit Kubernetes credentials, kubeconfig files, private keys, or access tokens.
- Keep test-only webhook components separate from production incident-response components.
- Future remediation workflows will use restricted, explicitly approved actions.

## Project Roadmap

This is an evolving reliability engineering project. The current published milestone establishes the monitoring, observability, and alerting foundation. Incident-response automation and advanced self-healing workflows will be developed in subsequent milestones.

---

**Author:** Mohit Khambekar
**GitHub:** https://github.com/IsMohit
