from sae import Avancar, Rodar, Direccao
from ecr.comportamento import Comportamento # Caminho absoluto porque a configuração de pastas (programa) é fixa

import random

class Explorar(Comportamento):
    """
    Classe que representa o comportamento "Explorar", herdando, por isso, da classe abstrata 'Comportamento'.
    """
    def __init__(self, prob_rotacao):
        """
        Construtor da classe
        @param prob_rotacao: probabilidade de rotação, num ponto distreto no tempo, do agente.
        """
        self.__prob_rotacao = prob_rotacao

    def activar(self, percepcao):
        """
        Normalmente, este método definiria como o comportamento reage a uma percepção. 
        Neste caso, o comportamento não precisa de receber informação, uma vez que age independentemente do seu ambiente.

        Com base num valor aleatóriamente gerado e na probabilidade de rotação escolhida, vai decidir se o agente,
        num ponto distreto no tempo, sofrerá alguma mudança na sua rota de movimento.

        Módulo Random:
            random.random(): gera um valor 'float' entre 0 e 1.
            random.choice(): retorna um elemento aleatório de uma sequência (como uma lista, tuplo ou string).
        Fix:
            Saída única via 'accao'.
        @param percepcao: Informação percebida pelo agente.
        @return Accao: Uma ação correspondente à percepção analisada.
        """
        accao = None
        if(random.random() < self.__prob_rotacao):
            direcao_aleatoria = random.choice(list(Direccao))
            accao = Rodar(direcao_aleatoria)
        else: 
            accao = Avancar()
        return accao