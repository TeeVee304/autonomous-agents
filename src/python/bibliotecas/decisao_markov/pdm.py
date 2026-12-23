from .mecanismo_utilidade import MecUtil

class PDM():
    """
    Classe que representa um Processo de Decisão de Markov (PDM). 

    Determina a utilidade de cada estado (@see MecUtil) e a política correspondente, 
    que associa a cada estado a ação de maior utilidade.

    @author: Bruno Pereira
    """
    def __init__(self, modelo, gama, delta_max):
        """
        Construtor da classe.
        @param modelo: Modelo do problema (@see ModeloPDM).
        @param gama: Fator de desconto das recompensas futuras, entre 0 e 1.
        @param delta_max: Variação máxima de utilidade com que se considera que o cálculo convergiu.
        """
        self.__modelo = modelo
        self.__mec_util = MecUtil(modelo, gama, delta_max)

    def politica(self, U):
        """
        Determina a política a partir da utilidade dos estados.
        @param U: Utilidade, no formato {estado: valor}.
        @return Política, no formato {estado: ação}. Omite os estados sem ações aplicáveis (terminais).
        """
        S = self.__modelo.S
        A = self.__modelo.A
        util_accao = self.__mec_util.util_accao

        pol = {s: max(A(s), key=lambda a: util_accao(s, a, U))
                for s in S() if A(s)} # Para cada estado SE houver uma ação correspondente
        return pol

    def resolver(self):
        """
        Resolve o problema, calculando a utilidade e a política.
        @return Tuplo (utilidade, política).
        """
        U = self.__mec_util.utilidade()
        pol = self.politica(U)
        return U, pol
