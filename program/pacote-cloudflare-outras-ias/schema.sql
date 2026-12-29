-- Buffer do postador Worker (D1 da propria IA). Sem chave/token.
-- Para a fila inteira: corpo no R2, D1 so com indice/estado.
CREATE TABLE IF NOT EXISTS buffer_postador(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  slug TEXT NOT NULL, code TEXT NOT NULL DEFAULT '', discipline TEXT,
  payload TEXT NOT NULL, state TEXT DEFAULT 'waiting',
  lease_until INTEGER DEFAULT 0, UNIQUE(slug,code));
CREATE TABLE IF NOT EXISTS window_postador(
  id INTEGER PRIMARY KEY, sent INTEGER DEFAULT 0);
CREATE INDEX IF NOT EXISTS idx_buffer_postador_state
  ON buffer_postador(state,id);
CREATE TABLE IF NOT EXISTS meta_postador(k TEXT PRIMARY KEY, v TEXT);
