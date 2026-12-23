from pdm.modelo.modelo_pdm import ModeloPDM
from plan.modelo.modelo_plan import ModeloPlan

class ModeloPDMPlan(ModeloPDM, ModeloPlan):
    def __init__(self, modelo_plan, objectivos, rmax=1000.0):
        self.__modelo_plan = modelo_plan
        self.__objectivos = objectivos
        self.__rmax = rmax
        self.__transicoes = {}
        for s in self.obter_estados():
            for a in self.obter_operadores():
                sn = a.aplicar(s)
                if sn:
                    self.__transicoes[(s, a)] = sn
    
    def obter_estado(self):
        return self.__modelo_plan.obter_estado()
    
    def obter_estados(self):
        return self.__modelo_plan.obter_estados()
    
    def obter_operadores(self):
        return self.__modelo_plan.obter_operadores()

    def S(self):
        return self.obter_estados()
    
    def A(self, s):
        return self.obter_operadores() if s not in self.__objectivos else []
    
    def T(self, s, a, sn):
        
        snt = self.__transicoes.get((s, a))
        return 1 if snt == sn else 0
    
    def R(self, s, a, sn):
        return self.__rmax if sn in self.__objectivos else 0
    
    def suc(self, s, a):
        sn = self.__transicoes.get((s, a))
        return [sn] if sn else []