import random
from pprint import pprint
import requests

n_random = random.randint(1, 1025)
url_pokemon = f"https://pokeapi.co/api/v2/pokemon/{n_random}/"
url_descripcion_pokemon = f"https://pokeapi.co/api/v2/pokemon-species/{n_random}/"
response = requests.get(url_pokemon)
response_descripcion = requests.get(url_descripcion_pokemon)
pokemon = response.json()
pokemon_description = response_descripcion.json()

def nombre_pokemon():
    pokemon_nombre = pokemon["name"]
    pprint(f"Pokemon: {pokemon_nombre}")


def tipos_pokemon():
    tipos_response = pokemon["types"]
    tipos = []
    for tipo in tipos_response:
        tipos.append(tipo["type"]["name"])
    pprint(f"Tipo(s): {tipos}")

def movimientos_pokemon():
    mov_response = pokemon["moves"]
    movimientos = []
    for movimiento in mov_response:
        movimientos.append(movimiento["move"]["name"])
    while len(movimientos) > 4:
        movimientos.pop()
    pprint(f"Movimientos: {movimientos}")

def stats_pokemon():
    stats_response = pokemon["stats"]
    stats = []
    for stat in stats_response:
        stats.append({stat["stat"]["name"]: stat["base_stat"]})
    pprint(f"Stats: {stats}")

def descripcion_pokemon():
    descripciones = pokemon_description["flavor_text_entries"]
    descripciones_list = []
    for descripcion in descripciones:
        descripciones_list.append(descripcion["flavor_text"])
    pprint(f"Descripción: {descripciones_list[0]}")

pprint(f"número de pokedex: {n_random}")
nombre_pokemon()
descripcion_pokemon()
tipos_pokemon()
movimientos_pokemon()
stats_pokemon()

# pprint(tipo)