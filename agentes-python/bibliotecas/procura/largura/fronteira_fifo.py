from ..base.fronteira import Fronteira

class FronteiraFIFO(Fronteira):
    """
    Fronteira de exploração implementada com o protocolo FIFO (First-In, First-Out). 

    Os nós são adicionados ao final da fronteira e removidos do início, 
    resultando numa exploração em largura (Breadth-First Search). 
    
    Deste modo, são explorados primeiro os nós mais antigos.

    @author: Bruno Pereira
    """
    def inserir(self, no):
        """
        PUBLIC. Adiciona um nó ao final da fronteira (FIFO).
        @param no: Nó que se pretende adicionar à fronteira.
        """
        self._nos.append(no)
