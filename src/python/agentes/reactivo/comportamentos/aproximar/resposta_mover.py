from sae import Accao
from bibliotecas.esquemas_reactivos.resposta import Resposta

class RespostaMover(Resposta):
    """
    Classe que representa uma resposta de movimento. Será utilizada, então, quando em resposta a um determinado estímulo, a ação mais
    indicada é o agente entrar em movimento.

    @author: Bruno Pereira
    """
    def __init__(self, direccao):
        super().__init__(Accao(direccao))