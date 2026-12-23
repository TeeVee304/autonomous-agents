from ecr.hierarquia import Hierarquia
from agente.controlo_react.reaccoes.aproximar.aproximar_alvo import AproximarAlvo
from agente.controlo_react.reaccoes.evitar.evitar_obst import EvitarObst
from agente.controlo_react.reaccoes.explorar.explorar_mem import ExplorarMem
from agente.controlo_react.reaccoes.explorar.explorar import Explorar

class Recolher(Hierarquia):
    """
    Classe que representa o comportamento "Recolher", um comportamento composto constituido por quatro comportamentos internos.
    Em ordem descrescente de prioridade:
        1. Aproximar Alvo - comportamento composto cujo mecanismo de seleção de ação é o de "prioridade", 
    em que em que as respostas são selecionadas com base numa cuja estrutura de prioridade dinâmica.
    Aproxima o agente dos alvos no seu campo de visão para futura recolha.
        2. Evitar Obstáculo - comportamento composto cujo mecanismo de seleção de ação é o de "hierarquia", 
    em que em que as respostas são selecionadas com base numa cuja estrutura de prioridade fixa.
    Afasta o agente dos obstáculos no seu campo de visão.
        3. Explorar com Memória - comportamento simples. O agente explora o meio com base no que conhece do ambiente, 
    evitando zonas que já explorou antes.
        4. Explorar - comportamento simples. O agente explora o meio pseudo-aleatóriamente.

    Uma vez que o objetivo principal do agente é recolher alvos, "Aproximar Alvo" é o comportamento de maior importânica.
    Depois, é também importante evitar obstáculos para que não hajam contratempos.
    Caso não haja um alvo próximo, o agente explorará o meio (comportamentos "ExplorarMem" e "Explorar"). 
    Assim, forma-se uma hierarquia fixa de prioridade de comportamentos.

    Fix:
        Na versão original, o 0.7 estava hard-coded na instância de 'Explorar'.
    """
    def __init__(self, prob_rotacao=0.7):
        super().__init__([AproximarAlvo(), EvitarObst(), ExplorarMem(), Explorar(prob_rotacao)])