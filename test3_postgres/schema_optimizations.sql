-- Add PRIMARY KEYS for data integrity
ALTER TABLE users ADD PRIMARY KEY (id);
ALTER TABLE addresses ADD PRIMARY KEY (id);

-- Add FOREIGN KEY constraint for referential integrity
ALTER TABLE addresses
ADD CONSTRAINT fk_addresses_user_id
FOREIGN KEY (user_id) REFERENCES users(id);

-- Composite index: user_id for filtering, created_at DESC to avoid sorting
CREATE INDEX idx_addresses_user_created
ON addresses(user_id, created_at DESC);
