import heapq
from ..base.fronteira import Fronteira

class FronteiraPrioridade(Fronteira):
    """
    Fronteira de exploração ordenada por prioridade, implementada com um heap (módulo heapq).

    A prioridade de cada nó é calculada por um avaliador no momento da inserção (@see Avaliador).
    É removido primeiro o nó com menor valor de prioridade, ou seja, o mais promissor.

    @author: Bruno Pereira
    """
    def __init__(self, avaliador):
        """
        Construtor da classe.
        @param avaliador: Avaliador que define a função de avaliação 'f(n)'.
        """
        super().__init__()
        self.__avaliador = avaliador

    def inserir(self, no):
        """
        PUBLIC. Calcula a prioridade de um nó e adiciona-o à fronteira.
        @param no: Nó que se pretende adicionar à fronteira.
        """
        no.prioridade = self.__avaliador.prioridade(no) # Atualizar a prioridade do nó
        heapq.heappush(self._nos, no)
    
    def remover(self):
        """
        PUBLIC. Remove o nó com menor valor de prioridade.
        @return Nó removido.
        """
        return heapq.heappop(self._nos)
