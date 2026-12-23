from bibliotecas.esquemas_reactivos.hierarquia import Hierarquia
from .aproximar.aproximar_alvo import AproximarAlvo
from .evitar.evitar_obstaculo import EvitarObst
from .explorar.explorar_memoria import ExplorarMem
from .explorar.explorar import Explorar

class Recolher(Hierarquia):
    """
    Comportamento composto "Recolher". Tem quatro comportamentos internos, por ordem decrescente de prioridade.
        1. AproximarAlvo (composto, com prioridade dinâmica) aproxima o agente dos alvos no seu campo de visão.
        2. EvitarObst (composto, com hierarquia fixa) roda o agente quando tem um obstáculo à sua frente.
        3. ExplorarMem (simples) faz o agente avançar enquanto encontrar situações que não constem da memória.
        4. Explorar (simples) move o agente de forma pseudoaleatória.

    A recolha de alvos é o objetivo principal, por isso AproximarAlvo tem a prioridade mais alta.
    Os comportamentos de exploração só são selecionados quando não há alvos visíveis nem obstáculos a evitar.

    @author: Bruno Pereira
    """
    def __init__(self, prob_rotacao=0.7):
        """
        Construtor da classe.
        @param prob_rotacao: Probabilidade de rotação do comportamento Explorar (padrão 0.7).
        """
        super().__init__([AproximarAlvo(), EvitarObst(), ExplorarMem(), Explorar(prob_rotacao)])
