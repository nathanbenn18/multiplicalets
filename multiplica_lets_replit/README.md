# Multiplica+Lets — Portal (100% Replit, sem e-mails)

**Stack**: FastAPI (Python) + Jinja (SSR), SQLite, upload local, sessões por cookie.
**Idioma**: PT-BR. **Dark mode** por padrão. **Mobile-first**.

## Como rodar no Replit
1. Crie um Repl Python vazio (ou importando este projeto).
2. Suba todos os arquivos desta pasta para o Replit.
3. Instale dependências (automaticamente pelo Replit) ou execute:
   ```
   pip install -r requirements.txt
   ```
4. Inicialize o banco e usuários de exemplo:
   ```
   python -m app.db.seed
   ```
5. Clique em **Run** (já configurado para `uvicorn main:app ...`).

## Acessos de exemplo
- Admin: **admin@multiplica** / **Admin12345!**
- Gestor: **gestor@multiplica** / **Gestor12345!**
- Colaborador: **user@multiplica** / **User12345!**

> Troque as senhas no menu “Minha conta”.

## Estrutura
- `app/routes/*` — rotas HTTP e telas
- `app/services/*` — regras de negócio (pontos, aprovações, uploads, backup etc.)
- `app/db/*` — engine, modelos e seed
- `app/templates/*` — páginas Jinja
- `app/static/*` — CSS/JS
- `data/*` — banco e uploads (não commitar em git, fazer backup)

## Backup
- Página `/admin/backup` gera ZIP com `data/app.db` + `data/uploads/`.
