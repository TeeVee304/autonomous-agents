from ..mec_proc.fronteira import Fronteira

class FronteiraFIFO(Fronteira):
    """
    Fronteira de exploração implementada com o protocolo FIFO (First-In, First-Out). 
    Consultar '10-pee-1', slides 17 a 24.

    Os nós são adicionados ao final da fronteira e removidos do início, 
    resultando numa exploração em largura (Breadth-First Search). 
    
    Deste modo, são explorados primeiro os nós mais antigos.
    """
    def inserir(self, no):
        """
        PUBLIC. Adiciona um nó ao final da fronteira (FIFO).
        @param no: Nó que se pretende adicionar à fronteira.
        """
        self._nos.append(no)