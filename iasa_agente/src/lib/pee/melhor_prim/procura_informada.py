from abc import ABC
from .procura_melhor_prim import ProcuraMelhorPrim

class ProcuraInformada(ProcuraMelhorPrim, ABC):
    """
    Classe abstrata que representa um algoritmo de procura informada ('12-pee-3', slides 12 a 32).

    Mecanismos de procura informada tiram partido de conhecimento do domínio do problema para ordenar a fronteira de exploração.
    Para o efeito, esta classe herda de ProcuraMelhorPrim, que disponibiliza a lógica para selecionar os nós mais prioritário
    para expansão.

    Ou seja, contrariamente à procura não informada, em que se efetua uma exploração exaustiva do espaço de estados, aqui
    ocorre uma exploração selectiva do espaço de estados ('12-pee-3', slide 12).

    Para o efeito, as subclasses devem especificar a função heurística 'h(n)' (@see Heuristica).
    """
    def procurar(self, problema, heuristica):
        """
        Executa o algoritmo de procura informada.
        Utiliza a função heurística fornecida para avaliar a prioridade dos estados e guiar a procura.

        @param problema: Problema que se pretende resolver
        @param heuristica: Instância da classe Heuristica que representa uma estimativa do custo do percurso
                           desde o nó 'n' até ao nó de objectivo.
        @return: Solução encontrada; 'None' se nenhuma solução for encontrada.
        """
        self._avaliador.heuristica = heuristica
        return super().procurar(problema)