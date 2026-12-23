from bibliotecas.modelo_problema.estado import Estado

class EstadoAgente(Estado):
    """ 
    A classe EstadoAgente representa o estado do agente no seu modelo interno do mundo, definido pela posição que ocupa.

    @author: Bruno Pereira
    """
    def __init__(self, posicao):
        """
        Construtor da classe.
        @param posicao: Posição do agente no ambiente, no formato (x, y).
        """
        self.__posicao = posicao
        self.__id_valor = hash(posicao)
    
    def id_valor(self):
        """
        Obtém o valor de identificação único do estado do agente.
        Este valor é usado para comparar estados e armazená-los em estruturas de dados.
        @return int: ID do estado.
        """
        return self.__id_valor

    @property
    def posicao(self):
        """
        Obtém a posição atual do agente no ambiente.
        """
        return self.__posicao
    
    @posicao.setter
    def posicao(self, nova_posicao):
        """
        Altera a posição do agente. O identificador do estado não é recalculado.
        """
        self.__posicao = nova_posicao
