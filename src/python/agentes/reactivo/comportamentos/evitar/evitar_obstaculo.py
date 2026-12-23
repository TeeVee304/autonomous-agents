from sae import Direccao
from bibliotecas.esquemas_reactivos.hierarquia import Hierarquia
from .evitar_direccao import EvitarDir

class EvitarObst(Hierarquia):
    """
    Comportamento composto cuja estrutura de prioridade é fixa, herdando, por isso, de 'Hierarquia'.

    Faz o agente rodar quando tem um obstáculo imediatamente à sua frente (@see RespostaEvitar).

    @author: Bruno Pereira
    """
    def __init__(self):
        """
        Construtor da classe EvitarObst.
        
        Para cada direção (NORTE, SUL, ESTE, OESTE), um objeto 'EvitarDir' é instanciado e incluído na lista de comportamentos.
        """
        super().__init__([EvitarDir(direccao) for direccao in Direccao])
