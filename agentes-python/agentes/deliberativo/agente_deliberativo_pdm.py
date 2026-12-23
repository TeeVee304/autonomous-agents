from sae import Agente
from .controlo_deliberativo import ControloDelib
from bibliotecas.planeamento.decisao_markov.planeador_pdm import PlaneadorPDM

class AgenteDelibPDM(Agente):
    """
    Agente deliberativo com planeamento por Processos de Decisão de Markov (PDM).

    Segue uma política que indica a melhor ação em cada estado, considerando todos os alvos (@see PlaneadorPDM).

    @author: Bruno Pereira
    """
    def __init__(self):
        """
        Construtor da classe. Utiliza um fator de desconto de 0.95.
        """
        super().__init__() 
        planeador = PlaneadorPDM(gama=0.95)
        self.__controlo = ControloDelib(planeador) 

    def executar(self):
        """
        Executa um passo do ciclo percepção-deliberação-acção e atualiza a vista do modelo interno.
        """
        percepcao = self._percepcionar() 
        accao = self.__controlo.processar(percepcao)
        self.__controlo.mostrar(self.vista)
        self._actuar(accao) 
