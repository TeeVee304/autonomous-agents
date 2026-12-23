from sae import Simulador
from agente.agente_delib import AgenteDelib
from agente.agente_delib_pdm import AgenteDelibPDM

if __name__ == "__main__":
    agente = AgenteDelibPDM()
    agente_inverso = AgenteDelib()
    
    simulador = Simulador(4, agente_inverso, vista_modelo=True)
    simulador.executar()