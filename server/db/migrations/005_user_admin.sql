-- Admin role for deployment-wide settings (e.g. LLM mode)

ALTER TABLE users
    ADD COLUMN IF NOT EXISTS is_admin BOOLEAN NOT NULL DEFAULT FALSE;

-- Existing admin user becomes admin (adjust username if needed)
UPDATE users SET is_admin = TRUE WHERE username = 'admin' AND is_admin = FALSE;
