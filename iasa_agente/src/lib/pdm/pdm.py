from .mec_util import MecUtil

class PDM():
    """
    TODO: Documentar.
    """
    def __init__(self, modelo, gama, delta_max):
        """
        @param modelo: ModeloPDM
        @param gama: double
        @param delta_max: double
        """
        self.__modelo = modelo
        self.__mec_util = MecUtil(modelo, gama, delta_max)

    def politica(self, U):
        """
        @param U: Utilidade
        @return Politica
        """
        S = self.__modelo.S
        A = self.__modelo.A
        util_accao = self.__mec_util.util_accao

        pol = {s: max(A(s), key=lambda a: util_accao(s, a, U))
                for s in S() if A(s)} # Para cada estado SE houver uma ação correspondente
        return pol

    def resolver(self):
        """
        @return Tuple<Utilidade, Politica>
        """
        U = self.__mec_util.utilidade()
        pol = self.politica(U)
        return U, pol
