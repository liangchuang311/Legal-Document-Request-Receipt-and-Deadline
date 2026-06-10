CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    role VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS batches (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS document_requests (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    responsible_id INTEGER REFERENCES users(id),
    responsible_name VARCHAR(100),
    batch_id INTEGER REFERENCES batches(id),
    impact_scope VARCHAR(200),
    deadline TIMESTAMP,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS deadlines (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    responsible_id INTEGER REFERENCES users(id),
    responsible_name VARCHAR(100),
    impact_scope VARCHAR(200),
    deadline_time TIMESTAMP,
    source_channel VARCHAR(20) DEFAULT 'manual',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS material_lists (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    responsible_id INTEGER REFERENCES users(id),
    responsible_name VARCHAR(100),
    deadline TIMESTAMP,
    source_channel VARCHAR(20) DEFAULT 'manual',
    amount DECIMAL(15, 2),
    quantity INTEGER,
    document_request_id INTEGER REFERENCES document_requests(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS business_backgrounds (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    responsible_id INTEGER REFERENCES users(id),
    responsible_name VARCHAR(100),
    source_channel VARCHAR(20) DEFAULT 'manual',
    amount DECIMAL(15, 2),
    version INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS legal_opinions (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    responsible_id INTEGER REFERENCES users(id),
    responsible_name VARCHAR(100),
    amount DECIMAL(15, 2),
    version INTEGER DEFAULT 1,
    risk_level VARCHAR(20) DEFAULT 'low',
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS supplement_tasks (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    responsible_id INTEGER REFERENCES users(id),
    responsible_name VARCHAR(100),
    version INTEGER DEFAULT 1,
    risk_level VARCHAR(20) DEFAULT 'low',
    conclusion TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS transfer_records (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    responsible_id INTEGER REFERENCES users(id),
    responsible_name VARCHAR(100),
    risk_level VARCHAR(20) DEFAULT 'low',
    conclusion TEXT,
    review_comment TEXT,
    document_request_id INTEGER REFERENCES document_requests(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS archive_directories (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    responsible_id INTEGER REFERENCES users(id),
    responsible_name VARCHAR(100),
    conclusion TEXT,
    review_comment TEXT,
    evidence_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS deadline_snapshots (
    id SERIAL PRIMARY KEY,
    deadline_id INTEGER REFERENCES deadlines(id),
    old_value VARCHAR(200),
    new_value VARCHAR(200),
    reason TEXT,
    reviewer_id INTEGER REFERENCES users(id),
    reviewer_name VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS audit_logs (
    id SERIAL PRIMARY KEY,
    entity_type VARCHAR(50) NOT NULL,
    entity_id INTEGER NOT NULL,
    action VARCHAR(50) NOT NULL,
    old_value TEXT,
    new_value TEXT,
    operator_id INTEGER REFERENCES users(id),
    operator_name VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_document_requests_code ON document_requests(code);
CREATE INDEX idx_document_requests_status ON document_requests(status);
CREATE INDEX idx_deadlines_code ON deadlines(code);
CREATE INDEX idx_deadlines_status ON deadlines(status);
CREATE INDEX idx_material_lists_code ON material_lists(code);
CREATE INDEX idx_users_email ON users(email);
