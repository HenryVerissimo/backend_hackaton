import json

from typing import List
from fastapi import APIRouter, status, HTTPException
from fastapi.responses import JSONResponse, Response

from src.repository.favorites_repository import FavoritePokemon


favorites_router = APIRouter()


@favorites_router.post("/favorites", status_code=status.HTTP_201_CREATED)
async def create_favorite_pokemon(pokemon_data: dict) -> JSONResponse:

    repo = FavoritePokemon()
    await repo.save_pokemon(pokemon_data=pokemon_data)

    return Response(status_code=status.HTTP_201_CREATED)


@favorites_router.get("/favorites", status_code=status.HTTP_200_OK)
async def select_favorite_pokemons(pokemon_data: dict) -> List[dict]:

    repo = FavoritePokemon()
    response_data = await repo.get_pokemons()

    return JSONResponse(content=response_data, status_code=status.HTTP_200_OK)


@favorites_router.delete("/favorites", status_code=status.HTTP_204_NO_CONTENT)
async def delete_favorite_pokemon(pokemon_data: dict) -> Response:

    repo = FavoritePokemon()
    delete = await repo.delete_pokemon(pokemon_data)

    if delete:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    
    raise HTTPException(detail="Não foi possível deletar o arquivo na base", status_code=status.HTTP_204_NO_CONTENT)
