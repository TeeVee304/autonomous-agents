"""
Exemplo de procura em espaço de estados aplicada ao problema de contagem.

Pretende-se contar de 0 até 9, ou mais, com os incrementos 1, 2 e -1. O custo de cada incremento é o seu quadrado.

    python -m exemplos.contagem
    python -m exemplos.contagem largura

A procura em profundidade sem limite não está disponível neste exemplo, porque não termina. 
O incremento -1 torna o espaço de estados infinito.

@author: Bruno Pereira
"""
import argparse

from .problema_contagem import ProblemaContagem
from bibliotecas.procura.base.procura_grafo import ProcuraGrafo
from bibliotecas.procura.largura.procura_largura import ProcuraLargura
from bibliotecas.procura.profundidade.procura_profundidade_limitada import ProcuraProfLim
from bibliotecas.procura.profundidade.procura_profundidade_iterativa import ProcuraProfIter
from bibliotecas.procura.melhor_primeiro.procura_custo_uniforme import ProcuraCustoUnif

VALOR_INICIAL = 0
VALOR_FINAL = 9
INCREMENTOS = [1, 2, -1]
PROF_MAX = 9

MECANISMOS = {
    "largura": ProcuraLargura,
    "profundidade-limitada": lambda: ProcuraProfLim(PROF_MAX),
    "profundidade-iterativa": ProcuraProfIter,
    "custo-uniforme": ProcuraCustoUnif
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Resolve o problema de contagem com um mecanismo de procura.")
    parser.add_argument("mecanismo", nargs="?", choices=list(MECANISMOS), default="custo-uniforme",
                        help="mecanismo de procura (padrão: custo-uniforme)")
    mec_proc = MECANISMOS[parser.parse_args().mecanismo]()

    problema = ProblemaContagem(VALOR_INICIAL, VALOR_FINAL, INCREMENTOS)
    solucao = mec_proc.procurar(problema)

    print(type(mec_proc).__name__)
    if solucao:
        passos = [passo.operador.incremento for passo in solucao]
        print(f"Solução: {passos}")
        print(f"Dimensão: {solucao.dimensao}")
        print(f"Custo: {solucao.custo}")
        print(f"Nós processados: {mec_proc.nos_processados}")
        print(f"Máximo de nós em memória: {mec_proc.nos_memoria}")
        if isinstance(mec_proc, ProcuraGrafo): # Só a procura em grafo regista os estados explorados
            print(f"Número de estados não repetidos: {mec_proc.nos_nao_repetidos}")
    else:
        print("Solução não encontrada.")
