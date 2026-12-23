from .avaliador_heur import AvaliadorHeur

class AvaliadorAA(AvaliadorHeur):
    """
    Implementa um avaliador para procura A* (@see ProcuraAA). Consultar '12-pee-3', slides 17 e 20 a 32.

    A prioridade de um nó é calculada combinando o custo acumulado desde o nó inicial até ao nó 'n' ('g(n)')
    com a estimativa heurística do custo do caminho restante até o objetivo ('h(n)').
    Logo, a função de avaliação é 'f(n) = g(n) + h(n)'.

    @see AvaliadorCustoUnif
    @see AvaliadorHeur
    """
    def prioridade(self, no):
        return no.custo + self._heuristica.h(no.estado)