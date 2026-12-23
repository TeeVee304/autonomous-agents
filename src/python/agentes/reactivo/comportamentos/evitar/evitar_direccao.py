from bibliotecas.esquemas_reactivos.reaccao import Reaccao
from .estimulo_obstaculo import EstimuloObst
from .resposta_evitar import RespostaEvitar

class EvitarDir(Reaccao):
    """
    Classe que representa uma reação de evitação de um obstáculo numa determinada direção.

    O estímulo ('EstimuloObst') deteta o contacto com um obstáculo nessa direção. A resposta ('RespostaEvitar') roda o agente
    90º, caso o obstáculo esteja à sua frente.

    @param direccao: Direção (e.g., NORTE, SUL, ESTE, OESTE) na qual a perceção será avaliada.
    @author: Bruno Pereira
    """
    def __init__(self, direccao):
        super().__init__(EstimuloObst(direccao), RespostaEvitar(direccao))
