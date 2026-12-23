from abc import ABC
from .procura_melhor_primeiro import ProcuraMelhorPrim

class ProcuraInformada(ProcuraMelhorPrim, ABC):
    """
    Classe abstrata que representa um algoritmo de procura informada.

    Mecanismos de procura informada tiram partido de conhecimento do domínio do problema para ordenar a fronteira de exploração.
    Para o efeito, esta classe herda de ProcuraMelhorPrim, que disponibiliza a lógica para selecionar os nós mais prioritários
    para expansão.

    A procura não informada explora exaustivamente o espaço de estados. Aqui a exploração é selectiva, orientada pela
    função heurística 'h(n)' recebida em 'procurar()' (@see Heuristica).

    @author: Bruno Pereira
    """
    def procurar(self, problema, heuristica):
        """
        Executa o algoritmo de procura informada.
        Utiliza a função heurística fornecida para avaliar a prioridade dos estados e guiar a procura.

        @param problema: Problema que se pretende resolver
        @param heuristica: Instância da classe Heuristica que representa uma estimativa do custo do percurso
                           desde o nó 'n' até ao nó de objectivo.
        @return Solução encontrada, ou 'None' se nenhuma solução for encontrada.
        """
        self._avaliador.heuristica = heuristica
        return super().procurar(problema)
