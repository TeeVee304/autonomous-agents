from bibliotecas.esquemas_reactivos.reaccao import Reaccao
from .estimulo_alvo import EstimuloAlvo
from .resposta_mover import RespostaMover

class AproximarDir(Reaccao):
    """
    Classe que representa uma reação de aproximação a um alvo numa determinada direção.

    O estímulo ('EstimuloAlvo') deteta um ALVO nessa direção e a resposta ('RespostaMover') move o agente no mesmo sentido.

    @param direccao: Direção (e.g., NORTE, SUL, ESTE, OESTE) na qual a perceção será avaliada e para onde será gerada a ação de movimento.
    @author: Bruno Pereira
    """
    def __init__(self, direccao):
        super().__init__(EstimuloAlvo(direccao), RespostaMover(direccao))
