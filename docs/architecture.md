# Project Architecture

## 1. Overview

The Self-Healing Infrastructure & Incident Response Platform is a
Kubernetes-based reliability lab.

It combines application deployment, metrics collection, centralized logging,
alerting, and controlled incident-response automation.

## 2. Main Components

### Application Layer
- Python Flask application.
- Health and readiness endpoints.
- Prometheus metrics endpoint.
- Structured application logs written to stdout/stderr.

### Container and Orchestration Layer
- Docker builds the application image.
- K3s runs the Kubernetes workloads using containerd.
- Kubernetes Deployments, Services, and health probes manage the application.

### Monitoring Layer
- Prometheus collects metrics.
- Node Exporter exposes host-level metrics.
- kube-state-metrics exposes Kubernetes object state.
- Grafana visualizes metrics.

### Logging Layer
- Grafana Alloy collects Kubernetes container logs.
- Loki stores centralized logs.
- Grafana provides log exploration using LogQL.

### Incident Response Layer
- Prometheus evaluates alert rules.
- Alertmanager routes and groups alerts.
- A restricted webhook receiver validates approved incidents.
- Ansible executes predefined remediation playbooks.
- Recovery is verified against the Kubernetes API and application health.

## 3. Incident Response Flow

1. An application or infrastructure issue occurs.
2. Prometheus detects the issue through metrics and alert rules.
3. Alertmanager receives and routes the alert.
4. The webhook receiver validates the incident type.
5. An approved Ansible playbook is executed.
6. Ansible interacts with the Kubernetes API.
7. The application and deployment are checked for recovery.
8. Incident results and timing are recorded.

## 4. Recovery Responsibilities

Kubernetes handles normal workload recovery, including replacing failed
Pods and restarting containers when configured health probes fail.

Ansible handles additional operational remediation, such as rolling back a
faulty application deployment and collecting diagnostic information.

Ansible should not duplicate Kubernetes' normal Pod replacement behavior.

## 5. Deployment Environment

- VMware virtual machine
- Ubuntu Linux
- Single-node K3s cluster
- Local Docker image build
- Local Kubernetes image import
- No paid cloud services

## 6. Security Considerations

- Do not expose arbitrary shell execution through the webhook.
- Allow only predefined incident types and playbooks.
- Restrict Kubernetes API permissions.
- Keep credentials and private configuration outside Git.
- Record remediation activity for troubleshooting and auditing.
