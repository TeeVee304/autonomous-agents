from .procura_informada import ProcuraInformada
from .aval.avaliador_aa import AvaliadorAA

class ProcuraAA(ProcuraInformada):
    """
    Implementação do mecanismo de procura A* (heurística admissível). Consultar '12-pee-3', slides 17 e 20 a 32.

    Recorre a um avaliador (@see AvaliadorAA) cuja função de avaliação é 'f(n) = g(n) + h(n)'.
    NOTE: 'g(n)' - Custo acumulado desde o nó inicial até ao nó 'n'.
    NOTE: 'h(n)' - Estimativa do custo do percurso desde o nó 'n' até ao nó de objectivo.

    A heurística h(n) é admissível se nunca sobrestimar o custo real de atingir o objetivo a partir de 'n', ou seja, 
    '0 <= h(n) <= h*(n)', onde 'h*(n)' é o custo mínimo real.

    Conclui-se, por isso, que a procura A*, combinando as melhores características da procura sôfrega (@see ProcuraSof) 
    e da busca de custo uniforme (@see ProcuraCustoUnif), é um mecanismo simultaneamente ótimo - encontra a solução de menor custo -
    e completo - encontra SEMPRE uma solução, se ela existir.
    """
    def __init__(self):
        super().__init__(AvaliadorAA())