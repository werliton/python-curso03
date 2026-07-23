from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get('/api/hello')
def hello_world():
    """
    Endpoint que exibe uma mensagem incrivel no mundo da programacao

    """
    return {'hello': 'world'}

@app.get('/api/restaurantes/')
def get_restaurantes(restaurante: str = Query(None)):
    """
    Endpoint que exibe os cardapios dos restaurantes
    """
    # buscar dados da api
    # verificar se o paramentro é none
    # caso sim, retornar todos os restaurante
    # caso nao, verificar a existencia e retornar caso exista
    # tratar em caso de erro
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

    response = requests.get(url)

    if response.status_code == 200:
        dados_json = response.json()

        # verificar se o paramentro é none
        if restaurante is None:
            return {
                'dados': dados_json
            }

        dados_restaurante = []
        # Filtro de dados pelo nome do restaurante via props
        for item in dados_json:
            nome_restaurante = item['Company']
            item_ = item['Item']
            item_price = item['price']
            item_description = item['description']

            if nome_restaurante == restaurante:
                dados_restaurante.append({
                    'item':item_,
                    'price': item_price,
                    'description': item_description
                })
        return {
            'restaurante':restaurante,'cardapio':dados_restaurante
        }

    else:
        return {
            'Erro': f'{response.status_code} - {response.text}'
        }
