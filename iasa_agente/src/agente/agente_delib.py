from sae import Agente
from control_delib.controlo_delib import ControloDelib
from plan.plan_pee.planeador_pee import PlaneadorPEE

class AgenteDelib(Agente):
    
    def __init__(self):
        super().__init__() 
        planeador = PlaneadorPEE()
        self.__controlo = ControloDelib(planeador) 

    def executar(self):
        percepcao = self._percepcionar() 
        accao = self.__controlo.processar(percepcao)
        self.__controlo.mostrar(self.vista)
        self._actuar(accao) 