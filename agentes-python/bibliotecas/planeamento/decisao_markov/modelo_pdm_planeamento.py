from bibliotecas.decisao_markov.modelo_pdm import ModeloPDM
from ..modelo_planeamento import ModeloPlan

class ModeloPDMPlan(ModeloPDM, ModeloPlan):
    """
    Adapta um modelo de planeamento ao formalismo de um Processo de Decisão de Markov.

    As transições são determinísticas, porque cada operador conduz, no máximo, a um estado sucessor. 
    Os objetivos são estados terminais. Só as transições para um objetivo têm recompensa.

    @author: Bruno Pereira
    """
    def __init__(self, modelo_plan, objectivos, rmax=1000.0):
        """
        Construtor da classe. Calcula antecipadamente todas as transições possíveis.
        @param modelo_plan: Modelo de planeamento a adaptar (@see ModeloPlan).
        @param objectivos: Lista de estados que representam os objetivos.
        @param rmax: Recompensa atribuída ao alcançar um objetivo (padrão 1000.0).
        """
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
        """
        @return Estado: Estado atual do agente.
        """
        return self.__modelo_plan.obter_estado()
    
    def obter_estados(self):
        """
        @return List<Estado>: Lista de todos os estados do modelo.
        """
        return self.__modelo_plan.obter_estados()
    
    def obter_operadores(self):
        """
        @return List<Operador>: Lista de todos os operadores do modelo.
        """
        return self.__modelo_plan.obter_operadores()

    def S(self):
        """
        @return List<Estado>: Conjunto de estados.
        """
        return self.obter_estados()
    
    def A(self, s):
        """
        @param s: Estado atual.
        @return List<Operador>: Ações aplicáveis, ou lista vazia se o estado for um objetivo.
        """
        return self.obter_operadores() if s not in self.__objectivos else []
    
    def T(self, s, a, sn):
        """
        @param s: Estado atual.
        @param a: Operador aplicado.
        @param sn: Estado sucessor.
        @return Probabilidade de transição, que é 1 se 'a' conduzir de 's' a 'sn' e 0 caso contrário.
        """
        snt = self.__transicoes.get((s, a))
        return 1 if snt == sn else 0
    
    def R(self, s, a, sn):
        """
        @param s: Estado atual.
        @param a: Operador aplicado.
        @param sn: Estado sucessor.
        @return Recompensa 'rmax' se 'sn' for um objetivo, 0 caso contrário.
        """
        return self.__rmax if sn in self.__objectivos else 0
    
    def suc(self, s, a):
        """
        @param s: Estado atual.
        @param a: Operador aplicado.
        @return List<Estado>: Lista com o estado sucessor, vazia se o operador não for aplicável.
        """
        sn = self.__transicoes.get((s, a))
        return [sn] if sn else []
