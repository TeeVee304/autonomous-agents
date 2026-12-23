from .procura_melhor_prim import ProcuraMelhorPrim
from .aval.avaliador_custo_unif import AvaliadorCustoUnif

class ProcuraCustoUnif(ProcuraMelhorPrim):
    """
    Classe que implementa o mecanismo de procura de custo uniforme ('12-pee-3', slides 4 a 10)

    Este algoritmo é uma especialização da procura melhor-primeiro (@see ProcuraMelhorPrim), em que a função de avaliação
    utilizada equivale ao custo acumulado desde o nó inicial até ao nó 'n' (@see AvaliadorCustoUnif).
    """
    def __init__(self):
        super().__init__(AvaliadorCustoUnif())