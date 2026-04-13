import requests

def obtener_pokemons():
    #1. URL de la API.
    url = "https://pokeapi.co/api/v2/pokemon"

    try:
        respuesta = requests.get(url)
        
        if respuesta.status_code == 200:
            datos = respuesta.json()
            lista_pokemon = datos['results']
            
            print("Primeros 20 Pokémon")
            
            #1.5. Se recorre la lista y se enumera.
            for indice, pokemon in enumerate(lista_pokemon, start=1):
                nombre = pokemon['name'].capitalize()
                print(f"{indice}. {nombre}")
            
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    obtener_pokemons()