"""
Executa um agente no simulador SAE.

    python executar.py
    python executar.py --agente pdm --ambiente 6
    python executar.py --agente pee --alvo distante
    python executar.py --agente reactivo --ambiente 1

@author: Bruno Pereira
"""
import argparse

from sae import Simulador
from sae.defamb import DEF_AMB
from agentes.reactivo.agente_reactivo import AgenteReactivo
from agentes.deliberativo.agente_deliberativo_pee import AgenteDelib
from agentes.deliberativo.agente_deliberativo_pdm import AgenteDelibPDM

def ler_argumentos():
    """
    Lê as opções da linha de comandos.
    @return Opções selecionadas (agente, ambiente e alvo).
    """
    parser = argparse.ArgumentParser(description="Executa um agente autónomo no simulador SAE.")
    parser.add_argument("--agente", choices=["reactivo", "pee", "pdm"], default="pee",
                        help="reactivo: comportamentos; pee: procura A*; pdm: processo de decisão de Markov (padrão: pee)")
    parser.add_argument("--ambiente", type=int, choices=sorted(DEF_AMB), default=4,
                        help="número do ambiente (padrão: 4)")
    parser.add_argument("--alvo", choices=["proximo", "distante"], default="proximo",
                        help="alvo a recolher primeiro; só se aplica ao agente pee (padrão: proximo)")
    args = parser.parse_args()
    if args.alvo == "distante" and args.agente != "pee":
        parser.error("--alvo só se aplica ao agente pee")
    return args

def criar_agente(tipo, alvo):
    """
    Cria um agente.
    @param tipo: Tipo de agente ("reactivo", "pee" ou "pdm").
    @param alvo: Alvo a recolher primeiro pelo agente "pee" ("proximo" ou "distante").
    @return Agente: Agente criado.
    """
    if tipo == "reactivo":
        return AgenteReactivo()
    if tipo == "pdm":
        return AgenteDelibPDM()
    return AgenteDelib(mais_distante=(alvo == "distante"))

if __name__ == "__main__":
    args = ler_argumentos()
    agente = criar_agente(args.agente, args.alvo)
    # O agente reativo não tem modelo interno para apresentar na segunda vista
    simulador = Simulador(args.ambiente, agente, vista_modelo=(args.agente != "reactivo"))
    simulador.executar()
