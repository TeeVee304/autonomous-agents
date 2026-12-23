from ..planeador import Planeador
from .problema_planeamento import ProblemaPlan
from .heuristica_distancia import HeurDist
from bibliotecas.procura.melhor_primeiro.procura_a_estrela import ProcuraAA
from .plano_pee import PlanoPEE

class PlaneadorPEE(Planeador):
    """
    Planeador baseado em Procura em Espaço de Estados (PEE).

    Obtém o percurso de menor custo até um único objetivo, com a procura A* e a distância euclidiana como heurística 
    (@see ProcuraAA, HeurDist).

    @author: Bruno Pereira
    """
    def __init__(self, mais_distante=False):
        """
        Construtor da classe.
        @param mais_distante: Se True, planeia para o objetivo mais distante. Por omissão, planeia para o mais próximo.
        """
        self.__mec_pee = ProcuraAA()
        self.__mais_distante = mais_distante
    
    def planear(self, modelo_plan, objectivos):
        """
        Gera um plano para o primeiro objetivo alcançável, pela ordem de preferência definida no construtor.
        @param modelo_plan: Modelo de planeamento (@see ModeloPlan).
        @param objectivos: Lista de objetivos, por ordem crescente de distância ao agente (@see MecDelib).
        @return PlanoPEE: Plano gerado, ou None se nenhum objetivo for alcançável.
        """
        for estado_final in reversed(objectivos) if self.__mais_distante else objectivos:
            problema = ProblemaPlan(modelo_plan, estado_final)
            heur_dist = HeurDist(estado_final)
            solucao = self.__mec_pee.procurar(problema, heur_dist)
            if solucao:
                return PlanoPEE(solucao)
