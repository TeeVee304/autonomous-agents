from bibliotecas.modelo_problema.problema import Problema
from .estado_contagem import EstadoContagem
from .operador_incremento import OperadorIncremento

class ProblemaContagem(Problema):
    """
    Problema de contagem, que consiste em alcançar ou ultrapassar um valor final por aplicação sucessiva de incrementos.

    @author: Bruno Pereira
    """
    def __init__(self, valor_inicial, valor_final, incrementos):
        """
        Construtor da classe.
        @param valor_inicial: Valor da contagem no estado inicial.
        @param valor_final: Valor a alcançar ou ultrapassar.
        @param incrementos: Lista de incrementos disponíveis. Cada um dá origem a um operador.
        """
        super().__init__(EstadoContagem(valor_inicial), 
                         [OperadorIncremento(incremento) for incremento in incrementos])
        self.__valor_final = valor_final
    
    def objectivo(self, estado):
        """
        @param estado: Estado a verificar.
        @return True se o valor do estado for igual ou superior ao valor final, False caso contrário.
        """
        return estado.valor >= self.__valor_final
