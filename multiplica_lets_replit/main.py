from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from starlette.staticfiles import StaticFiles
from app.routes import auth, dashboard, requisicoes, entregas, arquivos, saberes, pontos, ranking, notificacoes, admin
from app.services.security import SESSION_SECRET

app = FastAPI(title="Multiplica+Lets")

app.add_middleware(SessionMiddleware, secret_key=SESSION_SECRET, same_site="lax")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(requisicoes.router, prefix="/requisicoes", tags=["Requisições"])
app.include_router(entregas.router, tags=["Entregas"])
app.include_router(arquivos.router, tags=["Arquivos"])
app.include_router(saberes.router, prefix="/saberes", tags=["Central de Saberes"])
app.include_router(pontos.router, tags=["Pontos"])
app.include_router(ranking.router, tags=["Ranking"])
app.include_router(notificacoes.router, tags=["Notificações"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])
