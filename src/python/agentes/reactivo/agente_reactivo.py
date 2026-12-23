from sae import Agente
from .controlo_reactivo import ControloReact
from .comportamentos.recolher import Recolher

class AgenteReactivo(Agente):
    """ 
    Classe que representa um agente reativo.

    Neste tipo de arquitectura de agente o comportamento do sistema é gerado de forma reactiva, 
    com base em associações entre estímulos (referentes às percepções) e respostas (referentes às acções).

    Um agente reactivo é composto por conjuntos de reacções, as quais devem ser organizadas de forma modular em módulos 
    comportamentais designados comportamentos, de modo a reduzir a complexidade e a facilitar o desenvolvimento 
    e manutenção do agente.

    @author: Bruno Pereira
    """
    def __init__(self):
        """
        Construtor da classe. Associa o agente a um controlo reativo cujo comportamento de topo é Recolher.
        """
        super().__init__() 
        comportamento = Recolher(0.7)
        self.__controlo = ControloReact(comportamento) 
    
    def executar(self):
        """
        Executa um passo do ciclo percepção-reacção-acção.
        """
        percepcao = self._percepcionar() 
        accao = self.__controlo.processar(percepcao)
        self._actuar(accao) 
