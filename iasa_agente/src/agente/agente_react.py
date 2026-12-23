from sae import Agente
from agente.controlo_react.controlo_react import ControloReact
from .controlo_react.reaccoes.recolher import Recolher

class AgenteReactivo(Agente):
    """ 
    Classe que representa um agente reativo.

    Neste tipo de arquitectura de agente o comportamento do sistema é gerado de forma reactiva, 
    com base em associações entre estímulos (referentes às percepções) e respostas (referentes às acções).

    Um agente reactivo é composto por conjuntos de reacções, as quais devem ser organizadas de forma modular em módulos 
    comportamentais designados comportamentos, de modo a reduzir a complexidade e a facilitar o desenvolvimento 
    e manutenção do agente.
    """
    def __init__(self):
        super().__init__() 
        comportamento = Recolher(0.7)
        self.__controlo = ControloReact(comportamento) 
    
    """
    Método que define o ciclo percepção-reacção-acção de acordo com a arquitetura pretendida.
    """
    def executar(self):
        percepcao = self._percepcionar() 
        accao = self.__controlo.processar(percepcao)
        self._actuar(accao) 