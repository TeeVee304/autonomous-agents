import math
from sae import Accao
from mod.operador import Operador
from .estado_agente import EstadoAgente

class OperadorMover(Operador):
    """
    A classe OperadorMover representa um operador especializado para mover o agente no ambiente (@see Operador).

    Herda da classe abstrata Operador e implementa a lógica para aplicar o movimento e calcular o seu custo.
    """
    def __init__(self, modelo_mundo, direccao):
        """
        Construtor da classe.
        @param modeloMundo: Modelo do mundo no qual o operador será aplicado.
        @param direccao: Direção em que o agente se irá movimentar (NORTE, SUL, ESTE, OESTE).
        """
        self.__modelo_mundo = modelo_mundo
        self.__ang = direccao.value
        self.__accao = Accao(direccao)
    
    def aplicar(self, estado):
        """
        TODO: Documentar.
        """
        nova_posicao = self.__translacao(estado.posicao,
                                         self.__accao.passo,
                                         self.__ang)
        novo_estado = EstadoAgente(nova_posicao)
        if novo_estado in self.__modelo_mundo:
            return novo_estado

    def custo(self, estado, estado_suc):
        """
        TODO: Documentar.
        Se o custo for inferior a 1, será igualado a 1.
        """
        custo = math.dist(estado.posicao, estado_suc.posicao)
        return max(1, custo)

    def __translacao(self, pos_inicial, distancia, ang):
        """
        TODO: Documentar.
        """
        x, y = pos_inicial
        dx = round(distancia * math.cos(ang))
        dy = round(-distancia * math.sin(ang))
        nova_posicao = (x + dx, y + dy)
        return nova_posicao

    @property
    def ang(self):
        """
        Obtém o ângulo de movimento do agente. TODO: Documentar.
        """
        return self.__ang
    
    @property
    def accao(self):
        """
        TODO: Documentar.
        """
        return self.__accao