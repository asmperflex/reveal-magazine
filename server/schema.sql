-- Readers who asked for a PDF copy, and their answer about the Reveal letter. Safe to run on every deploy.
CREATE TABLE IF NOT EXISTS readers (
  id INTEGER PRIMARY KEY,
  email TEXT NOT NULL UNIQUE,
  device_token TEXT NOT NULL UNIQUE,       -- in the reader's cookie: can only send PDFs to this address
  mail_token TEXT NOT NULL UNIQUE,         -- in our letters: confirms, leaves or erases
  created_at INTEGER NOT NULL,
  seen_at INTEGER NOT NULL,
  letters TEXT NOT NULL DEFAULT 'none' CHECK (letters IN ('none', 'pending', 'confirmed', 'left')),
  consent_at INTEGER,                      -- when the box was ticked
  consent_text TEXT,                       -- the exact words beside the box
  consent_page TEXT,
  confirmed_at INTEGER,
  left_at INTEGER
);
CREATE TABLE IF NOT EXISTS sends (
  id TEXT PRIMARY KEY,                     -- also the key in the download link
  reader_id INTEGER NOT NULL,
  slug TEXT NOT NULL,
  ip TEXT NOT NULL,                        -- keyed hash, never the address itself; blanked after a day
  at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS sends_at ON sends (at);
CREATE INDEX IF NOT EXISTS sends_reader ON sends (reader_id, at);
-- The only list promotional mail may be sent to: ticked the box AND confirmed from their own mailbox.
CREATE VIEW IF NOT EXISTS mailing_list AS
  SELECT email, datetime(consent_at / 1000, 'unixepoch') AS consented, datetime(confirmed_at / 1000, 'unixepoch') AS confirmed, consent_page, mail_token
  FROM readers WHERE letters = 'confirmed';
