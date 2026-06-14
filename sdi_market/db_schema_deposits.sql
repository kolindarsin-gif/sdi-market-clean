-- Schema for MicroSDICash deposit system
-- Created: 2026-05-19

-- Table: deposits
CREATE TABLE IF NOT EXISTS deposits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    deposit_uuid VARCHAR(64) NOT NULL UNIQUE,
    client_id VARCHAR(64) NOT NULL,
    account_number VARCHAR(64) NOT NULL,
    agent_id VARCHAR(64) NOT NULL,
    amount_cents INTEGER NOT NULL,
    currency VARCHAR(8) NOT NULL DEFAULT 'HTG',
    fee_cents INTEGER NOT NULL DEFAULT 0,
    previous_balance_cents INTEGER,
    new_balance_cents INTEGER,
    deposit_type VARCHAR(64) DEFAULT 'deposit_main',
    status VARCHAR(32) DEFAULT 'pending',
    receipt_id INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    confirmed_at DATETIME,
    ip_address VARCHAR(64),
    device_info TEXT
);

-- Table: agent_commissions
CREATE TABLE IF NOT EXISTS agent_commissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    agent_id VARCHAR(64) NOT NULL,
    deposit_id INTEGER NOT NULL,
    commission_cents INTEGER NOT NULL,
    source_account VARCHAR(64), -- typically admin/main account debited
    credited BOOLEAN DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Table: receipts
CREATE TABLE IF NOT EXISTS receipts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    receipt_number VARCHAR(64) NOT NULL UNIQUE,
    client_id VARCHAR(64) NOT NULL,
    agent_id VARCHAR(64),
    deposit_id INTEGER,
    content TEXT, -- JSON or formatted receipt text
    pdf_blob BLOB, -- optional generated PDF
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Table: transaction_logs
CREATE TABLE IF NOT EXISTS transaction_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    transaction_type VARCHAR(64) NOT NULL,
    transaction_ref VARCHAR(128),
    actor_id VARCHAR(64),
    details TEXT, -- JSON
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Table: security_logs
CREATE TABLE IF NOT EXISTS security_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    action VARCHAR(128) NOT NULL,
    actor_id VARCHAR(64),
    ip_address VARCHAR(64),
    device_info TEXT,
    details TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Table: admin_settings
CREATE TABLE IF NOT EXISTS admin_settings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    key_name VARCHAR(128) NOT NULL UNIQUE,
    value_text TEXT,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Table: deposit_limits
CREATE TABLE IF NOT EXISTS deposit_limits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    min_amount_cents INTEGER DEFAULT 0,
    max_amount_cents INTEGER DEFAULT 10000000,
    daily_limit_cents INTEGER DEFAULT 50000000,
    per_agent_daily_limit_cents INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Optional: commission_rules table for per-agent or slab rules
CREATE TABLE IF NOT EXISTS commission_rules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    agent_id VARCHAR(64), -- NULL means global rule
    min_amount_cents INTEGER NOT NULL,
    max_amount_cents INTEGER NOT NULL,
    commission_cents INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_deposits_account ON deposits(account_number);
CREATE INDEX IF NOT EXISTS idx_deposits_client ON deposits(client_id);
CREATE INDEX IF NOT EXISTS idx_commissions_agent ON agent_commissions(agent_id);

-- Notes:
-- - Amounts stored in cents to avoid floating point issues.
-- - Integrate receipt generation with receipts.content or pdf_blob.
-- - Application must enforce security checks: account existence, active state,
--   agent authorization, PIN & final confirmation, limit checks, fraud detection.
