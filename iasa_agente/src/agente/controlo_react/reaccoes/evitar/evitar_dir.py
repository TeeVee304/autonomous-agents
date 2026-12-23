from ecr.reaccao import Reaccao
from agente.controlo_react.reaccoes.evitar.estimulo_obst import EstimuloObst
from agente.controlo_react.reaccoes.resposta.resposta_evitar import RespostaEvitar

class EvitarDir(Reaccao):
    """
    Classe que representa uma reação de evitação de um obstáculo numa determinada direção.

    Sendo esta uma reação simples, as associações estímulo-resposta são simplesmente definidas através de regras SE-ENTÃO.

    Esta reação é composta por dois componentes principais:
    - Um estímulo ('EstimuloObst') que deteta a presença de um elemento do tipo obstáculo numa determinada direção.
    - Uma resposta ('RespostaEvitar') que gera uma ação de evitação na mesma direção, caso o estímulo possua a intensidade necessária.

    Esta classe modulariza o comportamento de evitação de um obstáculo com base numa perceção direcional, podendo ser utilizada para criar 
    reações específicas para NORTE, SUL, ESTE ou OESTE.

    @param direccao: Direção (e.g., NORTE, SUL, ESTE, OESTE) na qual a perceção será avaliada e para onde será gerada a ação de evitação.
    """
    def __init__(self, direccao):
        super().__init__(EstimuloObst(direccao), RespostaEvitar(direccao))