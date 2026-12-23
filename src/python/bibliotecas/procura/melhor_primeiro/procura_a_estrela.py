from .procura_informada import ProcuraInformada
from .avaliadores.avaliador_a_estrela import AvaliadorAA

class ProcuraAA(ProcuraInformada):
    """
    Implementação do mecanismo de procura A* (heurística admissível).

    Recorre a um avaliador (@see AvaliadorAA) cuja função de avaliação é 'f(n) = g(n) + h(n)'.
    'g(n)' é o custo acumulado desde o nó inicial até ao nó 'n'.
    'h(n)' é a estimativa do custo do percurso desde o nó 'n' até ao nó de objectivo.

    A heurística h(n) é admissível se nunca sobrestimar o custo real de atingir o objetivo a partir de 'n', ou seja, 
    '0 <= h(n) <= h*(n)', onde 'h*(n)' é o custo mínimo real.

    A procura A* combina a procura sôfrega (@see ProcuraSof) com a de custo uniforme (@see ProcuraCustoUnif). 
    É ótima, porque encontra a solução de menor custo, e completa, porque encontra uma solução sempre que ela exista.

    @author: Bruno Pereira
    """
    def __init__(self):
        super().__init__(AvaliadorAA())
