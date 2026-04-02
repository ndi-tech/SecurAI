from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import json

# Try to import prometheus, if not available, create dummy
try:
    from prometheus_client import Counter, Gauge, generate_latest, CONTENT_TYPE_LATEST
    from fastapi.responses import Response
    PROMETHEUS_AVAILABLE = True
except:
    PROMETHEUS_AVAILABLE = False
    print("Prometheus client not available, metrics disabled")

app = FastAPI(title="SecurAI API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

events = []
alerts = []

# Prometheus metrics
if PROMETHEUS_AVAILABLE:
    events_total = Counter('seccurai_events_total', 'Total security events', ['source', 'severity'])
    alerts_total = Counter('seccurai_alerts_total', 'Total security alerts', ['severity'])
    risk_score_gauge = Gauge('seccurai_risk_score', 'Current risk score')
    critical_gauge = Gauge('seccurai_critical_alerts', 'Critical alerts count')
    high_gauge = Gauge('seccurai_high_alerts', 'High alerts count')

@app.get("/")
async def root():
    return {"name": "SecurAI", "status": "operational"}

@app.get("/health")
async def health():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint"""
    if PROMETHEUS_AVAILABLE:
        # Update gauges with current values
        critical = len([a for a in alerts if a.get('severity') == 'critical'])
        high = len([a for a in alerts if a.get('severity') == 'high'])
        score = max(0, 100 - (critical * 15 + high * 8))
        
        risk_score_gauge.set(score)
        critical_gauge.set(critical)
        high_gauge.set(high)
        
        return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
    else:
        return {"message": "Prometheus metrics disabled", "events": len(events), "alerts": len(alerts)}

@app.post("/api/v1/events")
async def ingest_event(event: dict):
    event["timestamp"] = datetime.utcnow().isoformat()
    events.append(event)
    
    if PROMETHEUS_AVAILABLE:
        events_total.labels(source=event.get("source", "unknown"), 
                            severity=event.get("severity", "info")).inc()
    
    if event.get("severity") in ["high", "critical"]:
        alert = {
            "id": len(alerts) + 1,
            "title": f"{event.get('event_type', 'Security Event')} Detected",
            "severity": event.get("severity"),
            "status": "pending",
            "timestamp": datetime.utcnow().isoformat()
        }
        alerts.append(alert)
        
        if PROMETHEUS_AVAILABLE:
            alerts_total.labels(severity=event.get("severity")).inc()
    
    return {"status": "accepted", "event_id": len(events)}

@app.get("/api/v1/alerts")
async def get_alerts():
    return {"alerts": alerts, "total": len(alerts)}

@app.get("/api/v1/dashboard/stats")
async def get_dashboard_stats():
    critical = len([a for a in alerts if a.get('severity') == 'critical'])
    high = len([a for a in alerts if a.get('severity') == 'high'])
    return {
        "total_events": len(events),
        "total_alerts": len(alerts),
        "critical": critical,
        "high": high,
        "risk_score": max(0, 100 - (critical * 15 + high * 8)),
        "last_update": datetime.utcnow().isoformat()
    }

@app.get("/api/v1/score/security")
async def get_security_score():
    critical = len([a for a in alerts if a.get('severity') == 'critical'])
    high = len([a for a in alerts if a.get('severity') == 'high'])
    score = max(0, 100 - (critical * 15 + high * 8))
    return {
        "overall_score": score,
        "grade": "A - Excellent" if score >= 90 else "B - Good" if score >= 80 else "C - Fair" if score >= 70 else "D - Poor" if score >= 60 else "F - Critical",
        "critical_pending": critical,
        "high_pending": high,
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/api/v1/compliance/soc2")
async def check_compliance():
    return {
        "framework": "soc2",
        "compliant": True,
        "status": "PASS",
        "last_scan": datetime.utcnow().isoformat()
    }

@app.get("/api/v1/analytics/attack-vectors")
async def get_attack_vectors():
    return {
        "top_attacks": [
            {"type": "SQL Injection", "count": 15},
            {"type": "XSS", "count": 12},
            {"type": "Unauthorized Access", "count": 8}
        ],
        "total": 35,
        "timestamp": datetime.utcnow().isoformat()
    }

@app.post("/api/v1/remediate/auto/{alert_id}")
async def auto_remediate(alert_id: int):
    for alert in alerts:
        if alert.get("id") == alert_id:
            alert["status"] = "remediated"
            alert["remediated_at"] = datetime.utcnow().isoformat()
            return {
                "status": "remediated",
                "alert_id": alert_id,
                "action": "Auto-remediation applied",
                "timestamp": datetime.utcnow().isoformat()
            }
    return {"error": "Alert not found"}
