-- SecurAI Database Schema
-- Run this in PostgreSQL to create tables

-- Security Events Table
CREATE TABLE IF NOT EXISTS security_events (
    id SERIAL PRIMARY KEY,
    source VARCHAR(100) NOT NULL,
    event_type VARCHAR(50) NOT NULL,
    severity VARCHAR(20),
    data JSONB,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    processed BOOLEAN DEFAULT FALSE
);

-- Security Alerts Table
CREATE TABLE IF NOT EXISTS security_alerts (
    id SERIAL PRIMARY KEY,
    event_id INTEGER REFERENCES security_events(id),
    threat_type VARCHAR(50),
    severity VARCHAR(20),
    confidence INTEGER,
    explanation TEXT,
    remediation TEXT,
    status VARCHAR(20) DEFAULT 'pending',
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Dashboard Stats View
CREATE OR REPLACE VIEW dashboard_stats AS
SELECT 
    COUNT(DISTINCT se.id) as total_events,
    COUNT(DISTINCT sa.id) as total_alerts,
    COUNT(DISTINCT CASE WHEN sa.severity = 'critical' THEN sa.id END) as critical_alerts,
    COUNT(DISTINCT CASE WHEN sa.severity = 'high' THEN sa.id END) as high_alerts,
    COUNT(DISTINCT CASE WHEN sa.severity = 'medium' THEN sa.id END) as medium_alerts,
    COUNT(DISTINCT CASE WHEN sa.severity = 'low' THEN sa.id END) as low_alerts
FROM security_events se
LEFT JOIN security_alerts sa ON se.id = sa.event_id
WHERE se.timestamp > NOW() - INTERVAL '24 hours';
