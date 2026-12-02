# Kubernetes Monitoring with Prometheus and Grafana on kind

Monitor a Flask app on a local kind cluster with Prometheus and Grafana, installed with Helm. The app exposes custom metrics, a Grafana dashboard visualizes them, and an alert rule fires when the app goes down.

Status: in progress. The metrics endpoint, ServiceMonitor and alert rule are done. The dashboard, screenshots and full write-up are coming next.

## What is built so far

- A Flask app with a /metrics endpoint: request counts and latency histograms
- A Helm chart with a named Service port and a ServiceMonitor, so Prometheus scrapes the app
- kube-prometheus-stack 94.4.0 on a two-node kind cluster
- A PrometheusRule that raises FlaskAppDown when no healthy pods are being scraped

## Still to come

- Grafana dashboard: request rate, p95 latency, available pods, restarts
- A demo that triggers the alert by scaling the app to zero
- Screenshots and setup instructions
