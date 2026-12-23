from ..plano import Plano

class PlanoPDM(Plano):
    """
    Plano definido por uma política, que associa uma ação a cada estado em vez de uma sequência de passos.

    @author: Bruno Pereira
    """
    def __init__(self, utilidade, politica):
        """
        Construtor da classe.
        @param utilidade: Utilidade dos estados, no formato {estado: valor}.
        @param politica: Política, no formato {estado: operador}.
        """
        self.__utilidade = utilidade
        self.__politica = politica

    def obter_accao(self, estado):
        """
        Obtém o operador que a política associa a um estado.
        @param estado: Estado atual do agente.
        @return Operador a aplicar, ou None se a política não abranger o estado.
        """
        if self.__politica:
            return self.__politica.get(estado)
    
    def mostrar(self, vista): 
        """
        Apresenta a utilidade de cada estado, representada por cor, e a política, representada por vetores.
        @param vista: O objeto responsável pela visualização (@see VistaAmb).
        """
        if self.__politica:
            # Mostrar utilidade
            for estado, valor in self.__utilidade.items():
                vista.mostrar_valor_posicao(estado.posicao, valor)
            # Mostrar política
            for estado, accao in self.__politica.items():
                vista.mostrar_vector(estado.posicao, accao.ang)
