import requests
import json

url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

response = requests.get(url)


if response.status_code == 200:
    dados_json = response.json()

    """
    {
    'Mc': [
        {
            item: '',
            price: 10,
        }
    ]
    }
    """
    dados_restaurantes = {}

    for item in dados_json:
        nome_restaurante = item['Company']
        item_ = item['Item']
        item_price = item['price']
        item_description = item['description']

        if nome_restaurante not in dados_restaurantes:
            dados_restaurantes[nome_restaurante] = []
        else:
            dados_restaurantes[nome_restaurante].append({
                'item':item_,
                'price': item_price,
                'description': item_description
            })

else:
    print(f"erro ao buscar dados da api: {response.status_code}")

# salvar os nomes de restaurantes em cada arquivo

for nome_restaurante, dados in dados_restaurantes.items():
    filename = f'{nome_restaurante}.json'

    with open(filename,'w') as file:
        json.dump(dados, file, indent=4)