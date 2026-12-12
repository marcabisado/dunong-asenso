-- Tinda multi-phone sync. One row per store, phone and record.
CREATE TABLE stores (
  id INTEGER PRIMARY KEY,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  pin_hash TEXT NOT NULL,
  salt TEXT NOT NULL,
  seq INTEGER NOT NULL DEFAULT 0,
  fails INTEGER NOT NULL DEFAULT 0,
  lock_until INTEGER NOT NULL DEFAULT 0,
  created INTEGER NOT NULL
);
CREATE TABLE devices (
  id INTEGER PRIMARY KEY,
  store_id INTEGER NOT NULL,
  token_hash TEXT NOT NULL UNIQUE,
  dev TEXT,
  name TEXT,
  created INTEGER NOT NULL
);
CREATE INDEX devices_store ON devices(store_id);
CREATE TABLE records (
  store_id INTEGER NOT NULL,
  kind TEXT NOT NULL,
  id TEXT NOT NULL,
  u INTEGER NOT NULL,
  seq INTEGER NOT NULL,
  data TEXT,
  PRIMARY KEY (store_id, kind, id)
) WITHOUT ROWID;
CREATE INDEX records_seq ON records(store_id, seq);
-- Limits how many stores one network can create per day.
CREATE TABLE creates (ip TEXT NOT NULL, day TEXT NOT NULL, n INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (ip, day)) WITHOUT ROWID;
