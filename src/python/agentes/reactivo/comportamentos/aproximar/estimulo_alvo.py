from sae import Elemento
from bibliotecas.esquemas_reactivos.estimulo import Estimulo

class EstimuloAlvo(Estimulo):
    """
    Classe que representa um estímulo com direção associada.

    A intensidade do estímulo depende da distância até um elemento alvo.
    Quanto maior a distância, menor a intensidade, seguindo uma função exponencial decrescente.

    @author: Bruno Pereira
    """
    def __init__(self, direccao, gama = 0.9):
        """
        Construtor da classe EstimuloAlvo.

        @param direccao: Direção na qual o estímulo será detectado (NORTE, SUL, ESTE, OESTE).
        @param gama: Fator de decaimento da intensidade do estímulo (padrão 0.9).
        """
        self.__direccao = direccao
        self.__gama = gama # Gama pertencerá ao intervalo [0, 1[

    def detetar(self, percepcao):
        """
        Detecta a intensidade do estímulo com base numa perceção do agente.

        O método procura a informação de percepção associada à direção especificada. 
        A perceção inclui o tipo de objeto, a distância e a posição. A posição não é necessária e é ignorada (_).
        
        Se o elemento detetado for um ALVO, a intensidade do estímulo é calculada como gama^distância. Caso contrário, a intensidade é 0.

        @param percepcao: Informação sensorial recebida pelo agente.
        @return Intensidade do estímulo, variando de 0 a 1.
        """
        elemento, distancia, _ = percepcao[self.__direccao]
        intensidade = (self.__gama)**distancia if elemento == Elemento.ALVO else 0.0
        return intensidade
