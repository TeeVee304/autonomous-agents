from .procura_informada import ProcuraInformada
from .avaliadores.avaliador_sofrego import AvaliadorSof

class ProcuraSof(ProcuraInformada):
    """
    Implementação do mecanismo de procura sôfrega (Greedy Search).

    Utiliza apenas a função heurística 'h(n)' para tomar decisões, 
    ignorando o custo acumulado do caminho percorrido até o momento ('g(n)'). 

    Pode não encontrar a solução com o menor custo acumulado, uma vez que prioriza escolhas locais imediatas.
    Embora possua, em geral, uma menor complexidade computacional, é, por essa razão, uma solução subótima.

    @author: Bruno Pereira
    """
    def __init__(self):
        super().__init__(AvaliadorSof())
