import json

from typing import List
from bson import json_util

from src.database.connection_db import get_session


class FavoritePokemon:

    @staticmethod
    async def save_pokemon(pokemon_data: dict) -> bool:
        client = await get_session()

        if client:
            db = client["hackathon"]
            collection= db["favoritos"]

            try:
                await collection.insert_one(pokemon_data)

                print("Dado adiconado na base com sucesso!")
                return True

            except Exception as e:
                print(f"Erro ao enviar dado para a base: {e}")
                return False
            
            finally:
                client.close()

    @staticmethod
    async def get_pokemons() -> List[dict]:
        client = await get_session()

        if client:
            db = client["hackathon"]
            collection= db["favoritos"]

            try:
                data = await collection.find().to_list()
                json_data = json.loads(json_util.dumps(data))


                print("Dados buscados com sucesso!")
                print(data)
                return json_data

            except Exception as e:
                print(f"Erro ao buscar dados na base: {e}")
                return []
            
            finally:
                client.close()

    @staticmethod
    async def delete_pokemon(pokemon_data: dict) -> bool:
        client = await get_session()


        if client:
            db = client["hackathon"]
            collection = db["favoritos"]

            try:
                await collection.delete_one(pokemon_data)
                print("Dado apagados com sucesso!")

                return True

            except Exception as e:
                print(f"Erro ao tentar deletar o registro {e}")

                return False


            finally:
                client.close()