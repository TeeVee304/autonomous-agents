from bibliotecas.modelo_problema.problema import Problema

class ProblemaPlan(Problema):
    """
    Problema de planeamento, que consiste em conduzir o agente do seu estado atual até um estado final.

    @author: Bruno Pereira
    """
    def __init__(self, modelo_plan, estado_final):
        """
        Construtor da classe.
        @param modelo_plan: Modelo que fornece o estado inicial e os operadores (@see ModeloPlan).
        @param estado_final: Estado de objetivo.
        """
        super().__init__(modelo_plan.obter_estado(), modelo_plan.obter_operadores())
        self.__estado_final = estado_final

    def objectivo(self, estado):
        """
        Verifica se um estado corresponde ao estado final.
        @param estado: Estado a verificar.
        @return True se o estado for o estado final, False caso contrário.
        """
        return estado == self.__estado_final
