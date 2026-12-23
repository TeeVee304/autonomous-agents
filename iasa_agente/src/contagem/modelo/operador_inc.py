from mod.operador import Operador
from .estado_cont import EstadoContagem

class OperadorIncremento(Operador):
    def __init__(self, incremento):
        self.incremento = incremento

    def aplicar(self, estado):
        return EstadoContagem(estado.valor + self.incremento)

    def custo(self, estado, estado_suc):
        return self.incremento ** 2