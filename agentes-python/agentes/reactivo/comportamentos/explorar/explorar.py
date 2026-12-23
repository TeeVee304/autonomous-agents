from sae import Avancar, Rodar, Direccao
from bibliotecas.esquemas_reactivos.comportamento import Comportamento

import random

class Explorar(Comportamento):
    """
    Classe que representa o comportamento "Explorar", um movimento pseudoaleatório que não depende do ambiente.

    @author: Bruno Pereira
    """
    def __init__(self, prob_rotacao):
        """
        Construtor da classe.
        @param prob_rotacao: Probabilidade de o agente rodar em cada passo.
        """
        self.__prob_rotacao = prob_rotacao

    def activar(self, percepcao):
        """
        Com probabilidade 'prob_rotacao', roda o agente para uma direção aleatória. Caso contrário, fá-lo avançar.
        @param percepcao: Informação percebida pelo agente. Não é utilizada por este comportamento.
        @return Accao: Ação de rodar ou de avançar.
        """
        accao = None
        if(random.random() < self.__prob_rotacao):
            direcao_aleatoria = random.choice(list(Direccao))
            accao = Rodar(direcao_aleatoria)
        else: 
            accao = Avancar()
        return accao
