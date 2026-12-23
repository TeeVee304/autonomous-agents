from .avaliador_heuristico import AvaliadorHeur

class AvaliadorAA(AvaliadorHeur):
    """
    Implementa um avaliador para procura A* (@see ProcuraAA).

    A prioridade de um nó é calculada combinando o custo acumulado desde o nó inicial até ao nó 'n' ('g(n)')
    com a estimativa heurística do custo do caminho restante até o objetivo ('h(n)').
    Logo, a função de avaliação é 'f(n) = g(n) + h(n)'.

    @see AvaliadorCustoUnif
    @see AvaliadorHeur
    @author: Bruno Pereira
    """
    def prioridade(self, no):
        """
        Calcula a prioridade de um nó, dada por 'f(n) = g(n) + h(n)'.
        @param no: Nó sujeito a avaliação.
        @return Valor de prioridade do nó (float).
        """
        return no.custo + self._heuristica.h(no.estado)
