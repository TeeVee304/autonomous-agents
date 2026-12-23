import math
from bibliotecas.procura.melhor_primeiro.heuristica import Heuristica

class HeurDist(Heuristica):
    """
    Heurística que estima o custo até ao estado final pela distância euclidiana.

    É admissível, porque cada movimento percorre uma unidade de distância com custo 1 
    e a distância em linha reta nunca excede o custo real.

    @author: Bruno Pereira
    """
    def __init__(self, estado_final):
        """
        Construtor da classe.
        @param estado_final: Estado de objetivo.
        """
        self.__estado_final = estado_final

    def h(self, estado):
        """
        Calcula a distância euclidiana entre um estado e o estado final.
        @param estado: Estado para o qual se pretende calcular a heurística.
        @return Distância (float).
        """
        return math.dist(estado.posicao, self.__estado_final.posicao)
