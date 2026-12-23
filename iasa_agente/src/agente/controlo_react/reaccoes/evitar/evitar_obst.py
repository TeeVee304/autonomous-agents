from sae import Direccao
from ecr.hierarquia import Hierarquia
from agente.controlo_react.reaccoes.evitar.evitar_dir import EvitarDir

class EvitarObst(Hierarquia):
    """
    Comportamento composto cuja estrutura de prioridade é fixa, herdando, por isso, 'Hierarquia'.

    TODO: Comentar
    """
    def __init__(self):
        """
        Construtor da classe EvitarObst.
        
        Gera uma lista por significado, indicando o formato dos elementos e como é gerado esse parâmetro.
        Para cada direção (NORTE, SUL, ESTE, OESTE), um objeto 'EvitarDir' é instanciado e incluído na lista.
        """
        super().__init__([EvitarDir(direccao) for direccao in Direccao])