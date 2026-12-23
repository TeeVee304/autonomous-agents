from mod.problema import Problema

class ProblemaPlan(Problema):
    """
    TODO: Documentar.
    """
    def __init__(self, modelo_plan, estado_final):
        super().__init__(modelo_plan.obter_estado(), modelo_plan.obter_operadores())
        self.__estado_final = estado_final

    def objectivo(self, estado):
        """
        @return bool
        """
        return estado == self.__estado_final