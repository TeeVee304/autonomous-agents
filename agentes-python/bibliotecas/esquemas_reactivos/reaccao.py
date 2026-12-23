from .comportamento import Comportamento

class Reaccao(Comportamento):
    """
    Classe que representa uma reação.
    Uma reação define de forma modular as associações entre estímulos (derivados da percepção) e respostas (geradoras de acção).

    @author: Bruno Pereira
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
        @param percepcao: Perceção da qual o estímulo é derivado.
        @return Accao: Ação gerada pela resposta ao estímulo, ou None se a intensidade do estímulo for nula.
        """
        intensidade = self.__estimulo.detetar(percepcao)
        if intensidade > 0.0:
            return self.__resposta.activar(percepcao, intensidade)
