from ..planeador import Planeador
from .plano_pdm import PlanoPDM
from .modelo_pdm_planeamento import ModeloPDMPlan
from bibliotecas.decisao_markov.pdm import PDM

class PlaneadorPDM(Planeador):
    """
    Planeador baseado em Processos de Decisão de Markov (PDM).

    Ao contrário de PlaneadorPEE, considera todos os objetivos em simultâneo. A política obtida indica 
    a ação a realizar em cada estado, sem ser necessário selecionar um objetivo.

    @author: Bruno Pereira
    """
    def __init__(self, gama=0.85, delta_max=1.0):
        """
        Construtor da classe.
        @param gama: Fator de desconto de recompensa (padrão 0.85)
        @param delta_max: Máximo valor de mudança de utilidade (padrão 1.0)
        """
        self.__gama = gama
        self.__delta_max = delta_max

    def planear(self, modelo_plan, objectivos):
        """
        Gera um plano a partir da utilidade e da política calculadas para o modelo recebido.
        @param modelo_plan: Modelo de planeamento (@see ModeloPlan).
        @param objectivos: Lista de estados que representam os objetivos.
        @return PlanoPDM: Plano gerado.
        """
        modelo_pdm_plan = ModeloPDMPlan(modelo_plan, objectivos)
        pdm = PDM(modelo_pdm_plan, self.__gama, self.__delta_max)
        utilidade, politica = pdm.resolver()
        return PlanoPDM(utilidade, politica)
