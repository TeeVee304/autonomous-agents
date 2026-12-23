class MecUtil():
    """
    A classe MecUtil representa o mecanismo de cálculo de utilidade de estados
    para um Processo de Decisão de Markov (PDM).

    @author: Bruno Pereira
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
        Calcula a utilidade de todos os estados por iteração de valor.

        Em cada iteração, a utilidade de um estado passa a ser a da sua melhor ação, avaliada com as utilidades da iteração 
        anterior. O cálculo termina quando a maior variação não excede 'delta_max'. A condição é verificada no final 
        ('while True' com 'break'), por não existir um ciclo do-while em Python.

        @return Utilidade, no formato {estado: valor}.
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
        Calcula a utilidade de uma ação, somando 'T(s,a,s') * R(s,a,s') + gama * U(s')' para cada sucessor s'.

        O termo 'gama * U(s')' não é ponderado por T(s,a,s'). O resultado só corresponde à equação de Bellman em modelos 
        determinísticos (um único sucessor, com probabilidade 1), como os utilizados neste projeto.

        @param s: Estado em que a ação é realizada.
        @param a: Ação a avaliar (operador).
        @param U: Utilidade dos estados, no formato {estado: valor}.
        @return Utilidade da ação.
        """
        T = self.__modelo.T         # Referência à função
        R = self.__modelo.R 
        gama = self.__gama  
        suc = self.__modelo.suc     # Variáveis explicativas (todas acima)

        return sum(T(s, a, sn) * R(s, a, sn) + gama * U[sn]
                   for sn in suc(s, a))
