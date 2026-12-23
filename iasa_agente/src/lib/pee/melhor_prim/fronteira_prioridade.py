import heapq
from ..mec_proc.fronteira import Fronteira

class FronteiraPrioridade(Fronteira):
    """
    TODO: Documentar.
    """
    def __init__(self, avaliador):
        super().__init__()
        self.__avaliador = avaliador

    def inserir(self, no):
        no.prioridade = self.__avaliador.prioridade(no) # Atualizar a prioridade do nó
        heapq.heappush(self._nos, no)
    
    def remover(self):
        return heapq.heappop(self._nos)