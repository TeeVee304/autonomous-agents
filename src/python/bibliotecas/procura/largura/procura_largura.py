from ..base.mecanismo_procura import MecanismoProcura
from .fronteira_fifo import FronteiraFIFO

class ProcuraLargura(MecanismoProcura):
    """
    Implementação do algoritmo de procura em largura (Breadth-First Search).

    Utiliza uma fronteira do tipo FIFO (First-In, First-Out), garantindo que os nós mais 
    próximos da raiz da árvore de procura sejam explorados primeiro (@see FronteiraFIFO).
    
    Esta estratégia garante que, se existir uma solução a uma profundidade finita,
    a primeira solução encontrada será a solução mais curta em termos de número de passos.

    @author: Bruno Pereira
    """
    def __init__(self):
        super().__init__(FronteiraFIFO())