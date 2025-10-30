from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import router as api_router
from app.deps import get_settings
from services.metrics import instrument


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(title="Equity / News Research RAG API")
    app.state.settings = settings

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/healthz")
    async def health_check() -> dict[str, str]:
        return {"status": "ok"}

    instrument(app)
    app.include_router(api_router)

    return app


app = create_app()
