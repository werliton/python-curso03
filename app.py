from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato
from modelos.cardapio.sobremesa import Sobremesa

restaurante_praca = Restaurante('praça', 'Gourmet')
bebida_suco = Bebida('Suco de Melancia', 5.0,'grande')
prato_paozinho = Prato('Paozinho',2.00,'O melhor pão da cidade')
pudim_de_leite = Sobremesa('Pudim de leite', 10.0, 'doce', 'que delicia', 'P')

restaurante_praca.adicionar_item_no_cardapio(bebida_suco)
restaurante_praca.adicionar_item_no_cardapio(prato_paozinho)
restaurante_praca.adicionar_item_no_cardapio(pudim_de_leite)


def main():
    restaurante_praca.exibir_cardapio()

if __name__ == '__main__':
    main()
