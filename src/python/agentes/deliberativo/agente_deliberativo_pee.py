from sae import Agente
from .controlo_deliberativo import ControloDelib
from bibliotecas.planeamento.procura.planeador_pee import PlaneadorPEE

class AgenteDelib(Agente):
    """
    Agente deliberativo com planeamento por Procura em Espaço de Estados (PEE).

    Desloca-se até um alvo de cada vez, pelo percurso de menor custo obtido com a procura A* (@see PlaneadorPEE).

    @author: Bruno Pereira
    """
    def __init__(self, mais_distante=False):
        """
        Construtor da classe.
        @param mais_distante: Se True, recolhe primeiro o alvo mais distante. Por omissão, recolhe o mais próximo.
        """
        super().__init__() 
        planeador = PlaneadorPEE(mais_distante)
        self.__controlo = ControloDelib(planeador) 

    def executar(self):
        """
        Executa um passo do ciclo percepção-deliberação-acção e atualiza a vista do modelo interno.
        """
        percepcao = self._percepcionar() 
        accao = self.__controlo.processar(percepcao)
        self.__controlo.mostrar(self.vista)
        self._actuar(accao) 
