from ..planeador import Planeador
from .plano_pdm import PlanoPDM
from plan.plan_pdm.mod.modelo_pdm_plan import ModeloPDMPlan
from pdm.pdm import PDM

"""
PERGUNTA: Qual é o efeito das alterações efetuadas no Planeador PEE em PlaneadorPDM?
RESPOSTA: Da forma que foi implementado, não há efeito. 
O Planeador PDM não depende do Planeador PEE, pois utiliza uma abordagem diferente para realizar o processo de planeamento.
Ou seja, se o agente foi configurado para utilizar o planeador baseado em processos de decisões de Markov, vai operar como esperado.
"""

class PlaneadorPDM(Planeador):
    
    def __init__(self, gama=0.85, delta_max=1.0):
        """
        @param gama: Fator de desconto de recompensa (default: 0.85)
        @param delta_max: Máximo valor de mudança de utilidade (default: 1.0)
        """
        self.__gama = gama
        self.__delta_max = delta_max

    def planear(self, modelo_plan, objectivos):
        """
        @param modelo_plan: ModeloPlan
        @param objectivos: List<Estado>
        @return Plano
        """
        modelo_pdm_plan = ModeloPDMPlan(modelo_plan, objectivos)
        pdm = PDM(modelo_pdm_plan, self.__gama, self.__delta_max)
        utilidade, politica = pdm.resolver()
        return PlanoPDM(utilidade, politica)