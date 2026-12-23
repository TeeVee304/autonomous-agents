from .avaliador_heur import AvaliadorHeur

class AvaliadorSof(AvaliadorHeur):
    """
    Implementa um avaliador para procura sôfrega (@see ProcuraSof). Consultar '12-pee-3', slides 17, 19 e 25.

    Neste algoritmo, a prioridade de um nó é determinada unicamente pela sua estimativa heurística ('h(n)').
    """
    def prioridade(self, no):
        return self._heuristica.h(no.estado)