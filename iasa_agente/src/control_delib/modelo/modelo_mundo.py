import math
from sae import Direccao, Elemento
from plan.modelo.modelo_plan import ModeloPlan
from .operador_mover import OperadorMover
from .estado_agente import EstadoAgente

class ModeloMundo(ModeloPlan):
    """
    A classe ModeloMundo representa o modelo interno do mundo do agente.
    Consultar '13-arq-delib', slide 8 e '13-arq-delib-exemp'.

    É responsável por manter o estado atual do agente, os estados válidos do ambiente, os elementos presentes no ambiente 
    e os operadores que o agente pode utilizar.

    Este modelo é utilizado pelo mecanismo de deliberação (@see MecDelib) para gerar objetivos
    e pelo mecanismo de planeamento para gerar planos de ação.
    """
    def __init__(self):
        """
        Construtor da classe. Inicializa o estado atual do agente, a lista de estados válidos, o dicionário de elementos,
        a lista de operadores aplicáveis e a flag de alteração.
        """
        self.__alterado = False
        self.__estado = None
        self.__estados = []
        self.__elementos = {}
        self.__operadores = [OperadorMover(self, direccao) for direccao in Direccao]

    def __contains__(self, estado):
        """
        TODO: Documentar.
        """
        return estado in self.__estados

    def obter_estado(self):
        """
        @return Estado atual do agente (@see Estado).
        """
        return self.__estado

    def obter_estados(self):
        """
        @return Lista de estados válidos do agente no ambiente.
        """
        return self.__estados

    def obter_operadores(self):
        """
        @return Lista de operadores do agente pode aplicar. 
        """
        return self.__operadores
    
    def obter_elemento(self, estado_agente):
        """
        Obtém o elemento presente num determinado estado do ambiente.
        TODO: Rever <==================================================================================================
        @param estado_agente: O estado do agente.
        @return Elemento presente no estado.
        """
        return self.__elementos.get(estado_agente.posicao)
    
    def distancia(self, estado):
        """
        Calcula a distância entre o estado atual do agente e um outro estado.
        @param estado: Estado para o qual calcular a distância.
        @return float: Distância entre o estado atual e o estado fornecido.
        """
        return math.dist(self.__estado.posicao, estado.posicao)

    def actualizar(self, percepcao):
        """
        Atualiza o modelo do mundo com base numa nova percepção do ambiente.
        @param percepcao: Informação sensorial.
        """
        self.__estado = EstadoAgente(percepcao.posicao)
        self.__alterado = self.__elementos != percepcao.elementos
        if self.__alterado:
            self.__elementos = percepcao.elementos
            self.__estados = [EstadoAgente(posicao) for posicao in percepcao.posicoes]

    def mostrar(self, vista):
        """
        Apresenta o modelo do mundo numa representação visual.
        @param vista: O objeto responsável pela visualização do modelo (@see VistaAmb). 
        """
        for (posicao, elemento) in self.__elementos.items():
            if elemento in [Elemento.ALVO, Elemento.OBSTACULO]:
                vista.mostrar_elemento(posicao, elemento)
        vista.marcar_posicao(self.__estado.posicao)

    @property
    def elementos(self):
        """
        Indica os elementos presentes no modelo do mundo.
        @return Dicionário que contém a posição e o elemento em cada posição.
        """
        return self.__elementos

    @property
    def alterado(self):
        """
        Flag que indica se o modelo do mundo foi alterado desde a última atualização.
        @return True se o modelo foi alterado; false caso contrário. 
        """
        return self.__alterado