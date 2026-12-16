from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.exc import IntegrityError
from starlette.middleware.sessions import SessionMiddleware


def create_app(database_url: str | None = None) -> FastAPI:
    resolved_database_url = database_url

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        pass

    app = FastAPI(title="Магазин комплектующих для пк", lifespan=lifespan)

    return app

app = create_app()