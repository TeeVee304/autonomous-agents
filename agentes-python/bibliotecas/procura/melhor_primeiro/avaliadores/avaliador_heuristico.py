from abc import ABC
from .avaliador import Avaliador

class AvaliadorHeur(Avaliador, ABC):
    """
    Classe abstrata que define um algoritmo de avaliação com uma função heurística associada (@see ProcuraInformada, Heuristica).

    @author: Bruno Pereira
    """
    def __init__(self):
        """
        Inicializa o avaliador com uma referência de heurística nula.
        """
        self._heuristica = None

    @property
    def heuristica(self):
        """
        Retorna a função heurística associada a este avaliador.
        """
        return self._heuristica
    
    @heuristica.setter 
    def heuristica(self, heuristica):
        """
        Define a função heurística associada a este avaliador.
        """
        self._heuristica = heuristica