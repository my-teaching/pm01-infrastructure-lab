-- Учебная база: одна таблица, чтобы разобраться с запросами и ключами.
CREATE TABLE IF NOT EXISTS tickets (
    id BIGSERIAL PRIMARY KEY,
    company TEXT NOT NULL,
    variant TEXT NOT NULL,
    unit_code TEXT NOT NULL,
    title VARCHAR(120) NOT NULL,
    category VARCHAR(50) NOT NULL DEFAULT 'Оборудование',
    priority VARCHAR(12) NOT NULL DEFAULT 'normal' CHECK (priority IN ('low', 'normal', 'high')),
    status VARCHAR(16) NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'in_progress', 'resolved')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS tickets_variant_idx ON tickets (company, variant, created_at DESC);
