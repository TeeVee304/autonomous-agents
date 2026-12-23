from modelo.problema_cont import ProblemaContagem
from pee.prof.procura_prof import ProcuraProfundidade
from pee.larg.procura_larg import ProcuraLargura
from pee.prof.procura_prof_lim import ProcuraProfLim
from pee.prof.procura_prof_iter import ProcuraProfIter
from pee.melhor_prim.procura_custo_unif import ProcuraCustoUnif

VALOR_INICIAL = 0
VALOR_FINAL = 9
INCREMENTOS = [1, 2, -1]

"""Definição do problema"""
problema = ProblemaContagem(VALOR_INICIAL, VALOR_FINAL, INCREMENTOS)

"""Teste da procura"""
mec_proc = ProcuraCustoUnif() # Podem ser aplicados diferentes mecanismos
# solucao = mec_proc.procurar(problema, 1, 5) # Para procura ProcuraProfIter
solucao = mec_proc.procurar(problema)

print("ProcuraCustoUnif")
if solucao:
    passos = [passo.operador.incremento for passo in solucao] 
    print(f"Solução: {passos}")
    print(f"Dimensão: {solucao.dimensao}")
    print(f"Custo: {solucao.custo}")
    print(f"Nós processados: {mec_proc.nos_processados}")
    print(f"Máximo de nós em memória: {mec_proc.nos_memoria}")
    print(f"Número de estados não repetidos: {mec_proc.nos_nao_repetidos}") # (??)
else:
    print("Solução não encontrada.")