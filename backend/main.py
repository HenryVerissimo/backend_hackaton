from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.routes.favorites_router import favorites_router

def create_app() -> FastAPI:

    app = FastAPI(
        title="API do backend - Hackaton",
        description="API utilizada para persistir e buscar informações no banco de dados."
    )

    app.include_router(favorites_router)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # aceita qualquer origem (incluindo null)
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    return app


app = create_app()


if __name__ == "__main__":

    import uvicorn



    uvicorn.run(app="main:app", host="127.0.0.1", port=8000, reload=True)