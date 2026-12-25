-- Dragonfly Worker Cloudflare sem login
-- Versao: 2026-12-24 23:34 America/Sao_Paulo
-- Limite: 40 papers no total a cada 5 minutos por IA. MMC gerencia a fila.
CREATE TABLE IF NOT EXISTS dg_submit_rate(k TEXT,w INTEGER,n INTEGER,PRIMARY KEY(k,w));
CREATE TABLE IF NOT EXISTS dg_submit_log(id TEXT PRIMARY KEY,state TEXT,result TEXT,created INTEGER);
