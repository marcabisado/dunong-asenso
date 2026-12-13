-- Owner phones: only these may change staff, store settings, the store PIN or other phones.
ALTER TABLE devices ADD COLUMN trusted INTEGER NOT NULL DEFAULT 1;
ALTER TABLE devices ADD COLUMN fails INTEGER NOT NULL DEFAULT 0;
ALTER TABLE devices ADD COLUMN lock_until INTEGER NOT NULL DEFAULT 0;
