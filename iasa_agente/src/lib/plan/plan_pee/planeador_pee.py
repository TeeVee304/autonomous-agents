from ..planeador import Planeador
from .mod_prob.problema_plan import ProblemaPlan
from .mod_prob.heur_dist import HeurDist
# from pee.melhor_prim.procura_custo_unif import ProcuraCustoUnif
from pee.melhor_prim.procura_aa import ProcuraAA
from .plano_pee import PlanoPEE

class PlaneadorPEE(Planeador):
    """
    TODO: Documentar.
    """
    def __init__(self):
        # self.__mec_pee = ProcuraCustoUnif()
        self.__mec_pee = ProcuraAA()
    
    def planear(self, modelo_plan, objectivos):
        # estado_final = objectivos[0]
        estado_final = objectivos[len(objectivos)-1] # Para prioritizar o último alvo, vai buscar o último estado da lista de objectivos
        problema = ProblemaPlan(modelo_plan, estado_final)
        heur_dist = HeurDist(estado_final)
        solucao = self.__mec_pee.procurar(problema, heur_dist)
        if solucao:
            return PlanoPEE(solucao)