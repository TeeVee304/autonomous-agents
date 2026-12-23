from sae import Agente
from control_delib.controlo_delib import ControloDelib
from plan.plan_pdm.planeador_pdm import PlaneadorPDM

class AgenteDelibPDM(Agente):
    
    def __init__(self):
        super().__init__() 
        planeador = PlaneadorPDM(gama=0.95)
        self.__controlo = ControloDelib(planeador) 

    def executar(self):
        percepcao = self._percepcionar() 
        accao = self.__controlo.processar(percepcao)
        self.__controlo.mostrar(self.vista)
        self._actuar(accao) 