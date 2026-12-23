from abc import ABC
from ..base.procura_grafo import ProcuraGrafo
from .fronteira_prioridade import FronteiraPrioridade

class ProcuraMelhorPrim(ProcuraGrafo, ABC):
    """
    Classe abstrata que implementa o algoritmo de procura melhor-primeiro (Best-First Search).

    Este mecanismo de procura recorre a um avaliador (@see Avaliador) para estimar a "desejabilidade" 
    (prioridade) de cada nó e expande os nós de maior prioridade primeiro (@see No#prioridade).

    A fronteira de exploração é implementada como uma fila de prioridade (priority queue), onde a
    prioridade de cada nó é determinada pela função de avaliação pretendida.

    Herda de ProcuraGrafo para lidar com espaços de estados que podem conter ciclos,
    mantendo o controlo de estados explorados para evitar redundância.

    @author: Bruno Pereira
    """
    def __init__(self, avaliador):
        """
        Construtor da classe.
        @param avaliador: Avaliador que define a função de avaliação 'f(n)' (@see Avaliador).
        """
        super().__init__(FronteiraPrioridade(avaliador))
        self._avaliador = avaliador

    def _manter(self, no):
        """
        Determina se um nó deve ser mantido na fronteira de exploração.

        Um nó é mantido se o seu estado ainda não foi explorado ou se
        um novo caminho para um estado já explorado tiver um custo menor do que o caminho previamente encontrado.
        """
        return no.estado not in self._explorados or \
               no.custo < self._explorados[no.estado].custo
