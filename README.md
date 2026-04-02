# 🔒 SecurAI - Autonomous Cloud Security Platform

[![Docker](https://img.shields.io/badge/Docker-Ready-blue)](https://docker.com)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-Frontend-blue)](https://reactjs.org/)
[![AI](https://img.shields.io/badge/AI-GROQ-purple)](https://groq.com)
[![Prometheus](https://img.shields.io/badge/Monitoring-Prometheus-orange)](https://prometheus.io)
[![Grafana](https://img.shields.io/badge/Dashboards-Grafana-red)](https://grafana.com)

## 🎯 What is SecurAI?

**SecurAI is an autonomous cloud security platform that detects, analyzes, and auto-remediates security threats using AI.**

It watches your cloud infrastructure (AWS, Azure, GCP), identifies threats like SQL injection and XSS attacks, and automatically blocks malicious activity - all while showing you a live security score.

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🔍 **Real-time Threat Detection** | Detects SQL injection, XSS, unauthorized access |
| 🤖 **AI-Powered Analysis** | 95% confidence scores using GROQ LLM |
| ⚡ **Auto-Remediation** | Automatically blocks malicious IPs |
| 📊 **Live Security Score** | 0-100 score showing your security posture |
| 🛡️ **Compliance Ready** | SOC2, HIPAA, PCI-DSS checks |
| 📈 **Full Monitoring** | Prometheus + Grafana dashboards |
| ☁️ **Multi-Cloud** | Works with AWS, Azure, GCP |

## 🏗️ Architecture

\\\
┌─────────────────────────────────────────────────────────────┐
│                    SecurAI Control Plane                     │
├─────────────────────────────────────────────────────────────┤
│  API (FastAPI)  │  Dashboard (React)  │  AI Agents (GROQ)   │
├─────────────────────────────────────────────────────────────┤
│  PostgreSQL (Events)  │  Redis (Cache)  │  MinIO (Storage)  │
├─────────────────────────────────────────────────────────────┤
│  Prometheus (Metrics)  │  Grafana (Visualization)          │
└─────────────────────────────────────────────────────────────┘
\\\

## 📊 Live Metrics

\\\
📊 Total Events: 10
🚨 Critical Alerts: 2
🟠 High Alerts: 3
🎯 Risk Score: 46/100
⚡ Auto-Remediated: 2 critical threats
\\\

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- GROQ API Key (free from [console.groq.com](https://console.groq.com))

### Installation

\\\ash
# Clone the repository
git clone https://github.com/ndi-tech/SecurAI.git
cd SecurAI

# Configure environment
cp .env.example .env
# Add your GROQ API key to .env

# Start all services
docker-compose up -d

# Access the platform
open http://localhost:8002/docs  # API Documentation
open http://localhost:3002       # Grafana Dashboard
\\\

## 🔧 Technology Stack

| Category | Technologies |
|----------|--------------|
| **Backend** | FastAPI, Python, PostgreSQL, Redis |
| **Frontend** | React, CSS3 |
| **AI/ML** | GROQ LLM (Mixtral 8x7B) |
| **DevOps** | Docker, Docker Compose |
| **Monitoring** | Prometheus, Grafana |
| **Storage** | MinIO (S3-compatible) |
| **Security** | OWASP ZAP, Trivy (integration ready) |

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| POST | /api/v1/events | Ingest security events |
| GET | /api/v1/alerts | List security alerts |
| GET | /api/v1/score/security | Get security score (0-100) |
| GET | /api/v1/compliance/soc2 | SOC2 compliance check |
| GET | /api/v1/analytics/attack-vectors | Attack pattern analysis |
| POST | /api/v1/remediate/auto/{id} | Auto-remediate threat |

## 🎯 Sample API Usage

\\\ash
# Create a security event
curl -X POST http://localhost:8002/api/v1/events \\
  -H "Content-Type: application/json" \\
  -d '{
    "source": "aws-cloudtrail",
    "event_type": "sql_injection_attempt",
    "severity": "critical",
    "data": {"ip": "45.33.22.11"}
  }'

# Check security score
curl http://localhost:8002/api/v1/score/security
\\\

## 📈 Grafana Dashboard

Once running, access Grafana at http://localhost:3002 (admin/admin)

Pre-configured dashboards show:
- Security events over time
- Risk score gauge
- Events by severity
- Alert history

## 🔜 Roadmap

- [ ] Slack/Teams notifications
- [ ] Multi-tenancy support
- [ ] Machine learning predictions
- [ ] Kubernetes deployment
- [ ] More compliance frameworks

## 🤝 Contributing

Contributions welcome! Please open an issue or PR.

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

## 👤 Author

**ndi-tech**
- GitHub: [@ndi-tech](https://github.com/ndi-tech)

## ⭐ Show Your Support

If this project helps you, please give it a star! ⭐

---

*Built with 🔒 for autonomous cloud security*
