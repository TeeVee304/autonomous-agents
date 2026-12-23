class MecUtil():
    """
    A classe MecUtil representa o mecanismo de cálculo de utilidade de estados
    para um Processo de Decisão de Markov (PDM). Consultar '15-pds.pdf', slides 31 a 35.
    """
    def __init__(self, modelo, gama, delta_max):
        """
        @param modelo: Uma instância de ModeloPDM que representa o modelo do mundo.
                       Inclui estados, ações, transições e recompensas.
        @param gama: O fator de desconto (gamma), um valor entre 0 e 1, que
                     determina a importância das recompensas futuras.
        @param delta_max: O valor máximo de diferença (delta) entre as utilidades.
        """
        self.__modelo = modelo
        self.__gama = gama
        self.__delta_max = delta_max

    def utilidade(self):
        """
        TODO: Comentar paralelo com do-while (slides).
        @return Utilidade
        """
        U = {s: 0.0 for s in self.__modelo.S()} 
        while True:
            U_ant = U.copy()
            delta = 0.0
            for s in self.__modelo.S():
                U[s] = max([self.util_accao(s, a, U_ant) 
                           for a in self.__modelo.A(s)], 
                           default=0.0) # Se não houver nenhuma ação aplicável
                delta = max(delta, abs(U[s] - U_ant[s]))
            if delta <= self.__delta_max:
                break
        return U

    def util_accao(self, s, a, U):
        """
        @param s: Estado
        @param a: Operador
        @param U: Utilidade
        """
        T = self.__modelo.T         # Referência à funcão
        R = self.__modelo.R 
        gama = self.__gama  
        suc = self.__modelo.suc     # Variáveis explicativas (todas acima)

        return sum(T(s, a, sn) * R(s, a, sn) + gama * U[sn]
                   for sn in suc(s, a))