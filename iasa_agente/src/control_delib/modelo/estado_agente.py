from mod.estado import Estado

class EstadoAgente(Estado):
    """ 
    A classe EstadoAgente representa o estado do agente no seu modelo interno do mundo.
    TODO: Rever.
    """
    def __init__(self, posicao):
        """
        Construtor da classe.
        @param posicao A posição do agente no ambiente.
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
        self.__posicao = nova_posicao