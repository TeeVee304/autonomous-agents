from .procura_melhor_primeiro import ProcuraMelhorPrim
from .avaliadores.avaliador_custo_uniforme import AvaliadorCustoUnif

class ProcuraCustoUnif(ProcuraMelhorPrim):
    """
    Classe que implementa o mecanismo de procura de custo uniforme.

    Este algoritmo é uma especialização da procura melhor-primeiro (@see ProcuraMelhorPrim), em que a função de avaliação
    utilizada equivale ao custo acumulado desde o nó inicial até ao nó 'n' (@see AvaliadorCustoUnif).

    @author: Bruno Pereira
    """
    def __init__(self):
        super().__init__(AvaliadorCustoUnif())
