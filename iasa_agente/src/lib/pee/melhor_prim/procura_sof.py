from .procura_informada import ProcuraInformada
from .aval.avaliador_sof import AvaliadorSof

class ProcuraSof(ProcuraInformada):
    """
    Implementação do mecânismo de procura sôfrega (Greedy Search). Consultar documento '12-pee-3', slides 17, 19 e 25.

    Utiliza apenas a função heurística 'h(n)' para tomar decisões, 
    ignorando o custo acumulado do caminho percorrido até o momento ('g(n)'). 

    Pode não encontrar a solução com o menor custo acumulado, uma vez que prioriza escolhas locais imediatas.
    Embora possua uma menor complexidade computacional é, por essa razão, uma solução sub-optima.

    TODO: Rever documentação.
    """
    def __init__(self, avaliador):
        super().__init__(AvaliadorSof())