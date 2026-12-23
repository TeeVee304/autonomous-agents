from sae import Direccao
from bibliotecas.esquemas_reactivos.prioridade import Prioridade
from .aproximar_direccao import AproximarDir

class AproximarAlvo(Prioridade):
    """
    Comportamento composto responsável por aproximar o agente dos alvos visíveis no ambiente.

    Herda de 'Prioridade', por isso a prioridade entre as reações varia ao longo da execução do programa.

    @author: Bruno Pereira
    """
    def __init__(self):
        """
        Construtor da classe AproximarAlvo.
        
        Para cada direção (NORTE, SUL, ESTE, OESTE), um objeto 'AproximarDir' é instanciado e incluído na lista de comportamentos.
        """
        super().__init__([AproximarDir(direccao) for direccao in Direccao])
