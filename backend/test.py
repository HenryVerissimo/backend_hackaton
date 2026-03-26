import asyncio
from src.repository.favorites_repository import FavoritePokemon


if __name__ == "__main__":

    repo = FavoritePokemon()
    asyncio.run(repo.save_pokemon(pokemon_data={"nome": "Pikachu", "cor": "Amarelo"}))