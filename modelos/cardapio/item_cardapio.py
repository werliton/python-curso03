from abc import ABC, abstractmethod

class ItemCardapio(ABC):
    def __init__(self,nome,preco):
        self._nome = nome
        self._preco = preco
        self._descricao = None
        self._tamanho = None
        self._tipo = None

    @abstractmethod
    def aplicar_desconto(self):
        pass