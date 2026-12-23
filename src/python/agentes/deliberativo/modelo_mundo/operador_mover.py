import math
from sae import Accao
from bibliotecas.modelo_problema.operador import Operador
from .estado_agente import EstadoAgente

class OperadorMover(Operador):
    """
    A classe OperadorMover representa um operador especializado para mover o agente no ambiente (@see Operador).

    Herda da classe abstrata Operador e implementa a lógica para aplicar o movimento e calcular o seu custo.

    @author: Bruno Pereira
    """
    def __init__(self, modelo_mundo, direccao):
        """
        Construtor da classe.
        @param modelo_mundo: Modelo do mundo no qual o operador será aplicado.
        @param direccao: Direção em que o agente se irá movimentar (NORTE, SUL, ESTE, OESTE).
        """
        self.__modelo_mundo = modelo_mundo
        self.__ang = direccao.value
        self.__accao = Accao(direccao)
    
    def aplicar(self, estado):
        """
        Desloca o agente um passo na direção do operador.
        @param estado: Estado de partida.
        @return EstadoAgente: Estado resultante, ou None se não for válido no modelo do mundo.
        """
        nova_posicao = self.__translacao(estado.posicao,
                                         self.__accao.passo,
                                         self.__ang)
        novo_estado = EstadoAgente(nova_posicao)
        if novo_estado in self.__modelo_mundo:
            return novo_estado

    def custo(self, estado, estado_suc):
        """
        Calcula o custo da transição, que é a distância euclidiana entre os dois estados, com o valor mínimo de 1.
        @param estado: Estado inicial.
        @param estado_suc: Estado pós-transição.
        @return Custo de transição.
        """
        custo = math.dist(estado.posicao, estado_suc.posicao)
        return max(1, custo)

    def __translacao(self, pos_inicial, distancia, ang):
        """
        Calcula a posição resultante de um deslocamento. 
        Como o eixo y do ambiente cresce para baixo, a componente vertical tem sinal contrário.
        @param pos_inicial: Posição inicial, no formato (x, y).
        @param distancia: Distância a percorrer.
        @param ang: Ângulo do movimento, em radianos.
        @return Nova posição, no formato (x, y).
        """
        x, y = pos_inicial
        dx = round(distancia * math.cos(ang))
        dy = round(-distancia * math.sin(ang))
        nova_posicao = (x + dx, y + dy)
        return nova_posicao

    @property
    def ang(self):
        """
        Obtém o ângulo de movimento do agente, em radianos.
        """
        return self.__ang
    
    @property
    def accao(self):
        """
        Obtém a ação do simulador correspondente a este operador (@see Accao).
        """
        return self.__accao
