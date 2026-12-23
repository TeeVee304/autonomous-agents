from ..base.fronteira import Fronteira

class FronteiraLIFO(Fronteira):
    """
    Fronteira de exploração implementada com o protocolo LIFO (Last-In, First-Out).

    Os nós são adicionados ao início da fronteira e removidos, também, do início,
    resultando numa exploração em profundidade (Depth-First Search). 
    
    Deste modo, são explorados primeiro os nós mais recentes.

    @author: Bruno Pereira
    """
    def inserir(self, no):
        """
        PUBLIC. Adiciona um nó ao início da fronteira (LIFO).
        @param no: Nó que se pretende adicionar à fronteira.
        """
        self._nos.insert(0, no)
