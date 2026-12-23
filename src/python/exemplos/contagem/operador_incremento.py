from bibliotecas.modelo_problema.operador import Operador
from .estado_contagem import EstadoContagem

class OperadorIncremento(Operador):
    """
    Operador que soma um incremento ao valor da contagem.

    @author: Bruno Pereira
    """
    def __init__(self, incremento):
        """
        Construtor da classe.
        @param incremento: Valor a somar. Pode ser negativo.
        """
        self.incremento = incremento

    def aplicar(self, estado):
        """
        @param estado: Estado sobre o qual o operador é aplicado.
        @return EstadoContagem: Estado com o valor incrementado.
        """
        return EstadoContagem(estado.valor + self.incremento)

    def custo(self, estado, estado_suc):
        """
        @return Quadrado do incremento. Penaliza os incrementos de maior valor absoluto.
        """
        return self.incremento ** 2
