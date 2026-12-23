from .comportamento import Comportamento

class Reaccao(Comportamento):
    """
    Classe que representa uma reação.
    Uma reação define de forma modular as associações entre estímulos (derivados da percepção) e respostas (geradoras de acção).
    """
    def __init__(self, estimulo, resposta):
        """
        Construtor da classe Reaccao.
        @param estimulo: Estímulo, derivado da percepção, que será associado a uma resposta.
        @param resposta: Resposta, geradora de ação, que será associada a um estímulo.
        """
        self.__estimulo = estimulo
        self.__resposta = resposta

    def activar(self, percepcao):
        """
        Caso o estímulo causado pela perceção seja suficientemente intenso, é gerada uma ação em resposta ao próprio.
        @param percepcao: Perceção da qual o estímulo é derivada.
        @return Accao: Ação gerada pela resposta ao estímulo.
        TODO: Análise do diagrama de sequência:
            Começa no ponto (1) do diagrama de sequência, em que o contexto, seja ele qual for, 
            ativa uma reação em função de uma perceção do agente.
        """
        intensidade = self.__estimulo.detetar(percepcao)  # Ponto (2) do diagrama de sequência: o agente é estimulado pela perceção.
        if intensidade > 0.0:
            return self.__resposta.activar(percepcao, intensidade)