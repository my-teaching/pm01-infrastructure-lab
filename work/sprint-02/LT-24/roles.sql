CREATE SCHEMA IF NOT EXISTS s2_lt;

CREATE TABLE IF NOT EXISTS s2_lt.shipments (
    id serial PRIMARY KEY,
    tracking text NOT NULL,
    destination text NOT NULL,
    unit_code text NOT NULL DEFAULT 'LT-24'
);

INSERT INTO s2_lt.shipments (tracking, destination, unit_code)
VALUES ('LT-24', 'Склад №4', 'LT-24');

CREATE ROLE s2_reader NOLOGIN;
CREATE ROLE s2_editor NOLOGIN;

GRANT USAGE ON SCHEMA s2_lt TO s2_reader, s2_editor;

GRANT SELECT ON s2_lt.shipments TO s2_reader;

GRANT SELECT, INSERT, UPDATE ON s2_lt.shipments TO s2_editor;

GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA s2_lt TO s2_editor;
