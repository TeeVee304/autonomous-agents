from .avaliador_heuristico import AvaliadorHeur

class AvaliadorSof(AvaliadorHeur):
    """
    Implementa um avaliador para procura sôfrega (@see ProcuraSof).

    Neste algoritmo, a prioridade de um nó é determinada unicamente pela sua estimativa heurística ('h(n)').

    @author: Bruno Pereira
    """
    def prioridade(self, no):
        """
        Calcula a prioridade de um nó, dada por 'f(n) = h(n)'.
        @param no: Nó sujeito a avaliação.
        @return Valor de prioridade do nó (float).
        """
        return self._heuristica.h(no.estado)
