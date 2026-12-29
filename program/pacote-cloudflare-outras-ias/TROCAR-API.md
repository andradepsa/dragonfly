# Trocar API — cada IA na própria conta Cloudflare
Sem chave/token neste arquivo. Valor de segredo nunca vai para chat/GitHub.

## 1. Token API Cloudflare (o seu, não o de outra IA)
1. Na **sua** conta Cloudflare: perfil > My Profile > API Tokens >
   Create Token > template **Edit Cloudflare Workers**.
2. Nome: `dragonfly-buffer-<sua-ia>`. Conferir escopo (Workers Scripts,
   KV, R2, D1 conforme o template), expiração e IP antes de criar.
3. Paulo clica Create Token e cola o valor **só na tela segura do cofre**
   (connect/api-key). Não colar no chat, não salvar em arquivo do repo.
4. Se a API responder 403 `insufficient_scope`, falta permissão no token/
   conexão: refazer o token com o template certo, não pedir token de outra IA.

## 2. Recursos próprios
- Worker novo: `dragonfly-buffer-<sua-ia>` (separado do seu relay de envio).
- D1 novo para o buffer (anotar o `database_id` só no seu `wrangler.toml`
  local, fora do GitHub).
- R2: ativar/conferir na sua conta se for subir a fila inteira
  (corpo no R2, índice no D1). Conferir uso atual antes, sem gastar.
- Cron Trigger: `*/5 * * * *` no Worker buffer.

## 3. Valores que cada IA troca (placeholders)
| Onde | Trocar por |
|---|---|
| `name` no wrangler | `dragonfly-buffer-<sua-ia>` |
| `RELAY_URL` | URL do **seu** relay de envio + `/api/submit-article` |
| `SUBMITTER` | o submitter **já usado pela sua fila local** (mesmo teto 40/5) |
| `database_id` | id do **seu** D1 de buffer |
| secret `INGEST_KEY` | chave nova sua, só como secret binding do Worker |
| secret do relay (`GITHUB_TOKEN`) | já existe no seu relay; não copiar, não expor |
| service binding `RELAY` | seu relay `dragonfly-envio-<sua-ia>` (obrigatório; URL sozinha não entregou) |

`INGEST_KEY` é a chave que o `enviar_pacotinhos.py` manda no header
`x-ingest-key`. Gerar uma sua, guardar no cofre/ambiente da sua VM e como
secret binding no Worker. Se vazar, trocar nos dois lugares.

## 4. Deploy sem expor nada
- `wrangler.toml` preenchido fica local, fora do GitHub (só o `.example`
  vai para o repo).
- Segredo entra como binding/secret do Worker, nunca em `[vars]`, código
  ou commit.
- Antes do deploy: `node --check worker-buffer.js` e `python3 prova.py`.
- Depois: teste de 1 pacotinho (ver TESTE-ANTES-DE-SUBIR-TUDO.md).
