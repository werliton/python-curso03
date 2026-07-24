from fastapi import FastAPI, Query
from pydantic import BaseModel
import requests

app = FastAPI()

class Cardapio(BaseModel):
    item: str
    price: float
    description: str

class RestauranteData(BaseModel):
    restaurante: str
    cardapio: list[Cardapio]

class ErrorResponse(BaseModel):
    erro: str

class AllData(BaseModel):
    dados: list[dict]

@app.get('/api/hello')
def hello_world():
    """
    Endpoint que exibe uma mensagem incrivel no mundo da programacao

    """
    return {'hello': 'world'}

@app.get('/api/restaurantes/')
def get_restaurantes(restaurante: str = Query(None), skip: int = 0, limit: int = 10) -> RestauranteData | AllData | ErrorResponse:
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
    max_limit = skip + limit

    if response.status_code == 200:
        dados_json = response.json()

        # verificar se o paramentro é none
        if restaurante is None:
            return AllData(dados=dados_json[skip:max_limit])

        dados_restaurante: list[Cardapio] = []
        # Filtro de dados pelo nome do restaurante via props
        for item in dados_json:
            nome_restaurante = item['Company']
            item_ = item['Item']
            item_price = item['price']
            item_description = item['description']

            if nome_restaurante == restaurante:
                dados_restaurante.append(Cardapio(item=item_, price=item_price, description=item_description))

        return RestauranteData(
            restaurante=restaurante, cardapio=dados_restaurante[skip:max_limit]
        )

    else:
        return ErrorResponse(erro=f'{response.status_code} - {response.text}')

@app.get('/api/restaurante/{restaurante}')
def get_restaurante(restaurante, skip: int = 0, limit: int = 10):
    response = requests.get('https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json')
    found_items = 0
    max_limit = skip + limit

    if response.status_code == 200:
        dados_json = response.json()

        cardapio = []
        for item in dados_json:
            if item.get('Company') == restaurante:
                if found_items >= skip:
                    cardapio.append({
                        'item': item.get('Item'),
                        'preco': item.get('price'),
                        'descricao': item.get('description')
                    })

                found_items +=1

                if len(cardapio) == max_limit:
                    break

        return {
            'restaurante': restaurante,
            'cardapio': cardapio
        }
    else:
        return {
            "erro": f'{response.status_code} - {response.text}'
        }

# codigo pythonic
def obter_cardapio_compacto(restaurante, dados_json, skip=0,limit=10):
    cardapio_completo = [
        {
            'item': item.get('Item'),
            'preco': item.get('price'),
            'descricao': item.get('description')
        }
        for item in dados_json if item.get('Company') == restaurante
    ]

    return {
        'restaurante': restaurante,
        'cardapio': cardapio_completo[skip:skip+limit]
    }
