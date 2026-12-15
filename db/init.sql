CREATE TABLE IF NOT EXISTS incidents (
    id SERIAL PRIMARY KEY,
    service_name VARCHAR(100) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    status VARCHAR(20) DEFAULT 'OPEN',
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO incidents (service_name, severity, status, description) VALUES
    ('auth-gateway', 'HIGH', 'RESOLVED', 'Elevated 502 latency detected during peak traffic'),
    ('billing-worker', 'LOW', 'OPEN', 'Scheduled index maintenance required');
