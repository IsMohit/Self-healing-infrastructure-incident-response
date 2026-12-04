# Self-Healing Infrastructure & Incident Response Platform

A Kubernetes-based infrastructure reliability lab that combines monitoring,
centralized logging, alerting, and automated incident response.

The project demonstrates how infrastructure failures can be detected,
investigated, and recovered using Kubernetes-native recovery mechanisms
and Ansible automation.

## Objectives

- Deploy a containerized application on a single-node K3s cluster.
- Monitor application and infrastructure metrics using Prometheus.
- Visualize metrics using Grafana.
- Centralize application and Kubernetes logs using Loki and Grafana Alloy.
- Detect failures using Prometheus alert rules.
- Route alerts through Alertmanager.
- Automate approved remediation actions using Ansible.
- Verify application recovery and record incident response results.

## Technology Stack

| Area | Technologies |
|---|---|
| Operating System | Ubuntu Linux |
| Containerization | Docker |
| Kubernetes | K3s, kubectl |
| Application | Python, Flask |
| Monitoring | Prometheus, Node Exporter, kube-state-metrics |
| Visualization | Grafana |
| Logging | Loki, Grafana Alloy |
| Alerting | Alertmanager |
| Automation | Ansible |
| Version Control | Git, GitHub |
| CI Validation | GitHub Actions |

## Architecture Overview

The application runs inside K3s. Prometheus collects application and
infrastructure metrics, while Grafana provides visualization.

Grafana Alloy collects container logs and forwards them to Loki.
Prometheus evaluates alert rules and sends notifications to Alertmanager.

Approved incidents can trigger a restricted webhook receiver, which invokes
specific Ansible playbooks to perform controlled remediation through the
Kubernetes API.

## Recovery Strategy

The project demonstrates two recovery layers:

1. Kubernetes-native recovery, such as replacing failed Pods and restarting
   containers when health checks fail.
2. Ansible-based incident response, such as rolling back a faulty application
   deployment and collecting diagnostic information.

## Project Status

- [x] Environment assessment
- [x] Local project workspace created
- [ ] Infrastructure installation
- [ ] Sample application development
- [ ] Kubernetes deployment
- [ ] Monitoring setup
- [ ] Centralized logging
- [ ] Alerting configuration
- [ ] Ansible incident response
- [ ] Failure simulation and testing
- [ ] Documentation and demonstration

## Running Environment

The initial implementation targets a single-node K3s cluster running inside
an Ubuntu VMware virtual machine. No paid cloud infrastructure is required.

## Security

Credentials, kubeconfig files, private keys, and other sensitive information
must not be committed to this repository.

## License

To be selected.
