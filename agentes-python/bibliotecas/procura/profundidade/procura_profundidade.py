from ..base.mecanismo_procura import MecanismoProcura
from .fronteira_lifo import FronteiraLIFO

class ProcuraProfundidade(MecanismoProcura):
    """
    Implementação do algoritmo de procura em profundidade (Depth-First Search).

    Utiliza uma fronteira do tipo LIFO (Last-In, First-Out), explorando os nós mais
    recentes na árvore de procura até atingir um estado objetivo ou um beco sem saída.

    Esta estratégia pode encontrar soluções rapidamente, mas não garante que a primeira solução encontrada seja a mais curta, 
    nem que seja encontrada uma solução.

    @author: Bruno Pereira
    """
    def __init__(self):
        super().__init__(FronteiraLIFO())
