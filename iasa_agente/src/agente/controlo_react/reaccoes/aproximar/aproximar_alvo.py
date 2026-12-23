from sae import Direccao
from ecr.prioridade import Prioridade
from agente.controlo_react.reaccoes.aproximar.aproximar_dir import AproximarDir

class AproximarAlvo(Prioridade):
    """
    Comportamento composto responsável por aproximar o agente dos alvos visíveis no ambiente.

    Este comportamento é derivado da estrutura 'Prioridade', pelo que a sua estrutura de prioridade é dinâmica, ou seja,
    varia ao longo da execução do programa.
    """
    def __init__(self):
        """
        Construtor da classe AproximarAlvo.
        
        Gera uma lista por significado, indicando o formato dos elementos e como é gerado esse parâmetro.
        Para cada direção (NORTE, SUL, ESTE, OESTE), um objeto 'AproximarDir' é instanciado e incluído na lista.
        """
        super().__init__([AproximarDir(direccao) for direccao in Direccao]) # Enum Direccao: NORTE, SUL, ESTE, OESTE