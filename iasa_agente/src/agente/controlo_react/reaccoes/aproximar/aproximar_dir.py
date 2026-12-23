from ecr.reaccao import Reaccao
from agente.controlo_react.reaccoes.aproximar.estimulo_alvo import EstimuloAlvo
from agente.controlo_react.reaccoes.resposta.resposta_mover import RespostaMover

class AproximarDir(Reaccao):
    """
    Classe que representa uma reação de aproximação a um alvo numa determinada direção.

    Sendo esta uma reação simples, as associações estímulo-resposta são simplesmente definidas através de regras SE-ENTÃO.

    Esta reação é composta por dois componentes principais:
    - Um estímulo ('EstimuloAlvo') que deteta a presença de um elemento do tipo ALVO numa determinada direção.
    - Uma resposta ('RespostaMover') que gera uma ação de movimento na mesma direção, caso o estímulo seja suficientemente intenso.

    Esta classe modulariza o comportamento de aproximação a um alvo com base numa perceção direcional, podendo ser utilizada para criar 
    reações específicas para NORTE, SUL, ESTE ou OESTE.

    @param direccao: Direção (e.g., NORTE, SUL, ESTE, OESTE) na qual a perceção será avaliada e para onde será gerada a ação de movimento.
    """
    def __init__(self, direccao):
        super().__init__(EstimuloAlvo(direccao), RespostaMover(direccao))