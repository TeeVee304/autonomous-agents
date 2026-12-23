"""
Teste dos mecanismos de procura, aplicados ao problema de contagem de 0 até 9.

    python -m testes.teste_procura

As verificações são feitas com 'assert'. Se uma condição for falsa, a execução termina com AssertionError.
"""
from bibliotecas.procura.largura.procura_largura import ProcuraLargura
from bibliotecas.procura.profundidade.procura_profundidade import ProcuraProfundidade
from bibliotecas.procura.profundidade.procura_profundidade_limitada import ProcuraProfLim
from bibliotecas.procura.profundidade.procura_profundidade_iterativa import ProcuraProfIter
from bibliotecas.procura.melhor_primeiro.heuristica import Heuristica
from bibliotecas.procura.melhor_primeiro.procura_custo_uniforme import ProcuraCustoUnif
from bibliotecas.procura.melhor_primeiro.procura_sofrega import ProcuraSof
from bibliotecas.procura.melhor_primeiro.procura_a_estrela import ProcuraAA
from exemplos.contagem.problema_contagem import ProblemaContagem

VALOR_FINAL = 9

class HeuristicaContagem(Heuristica):
    """
    Heurística que estima o custo pela diferença até ao valor final.
    É admissível, porque avançar uma unidade tem custo mínimo de 1.

    @author: Bruno Pereira
    """
    def h(self, estado):
        """
        @param estado: Estado para o qual se pretende calcular a heurística.
        @return Diferença até ao valor final, ou 0 se este já tiver sido alcançado.
        """
        return max(0, VALOR_FINAL - estado.valor)

def teste_mecanismo(mec_proc, dimensao, custo, incrementos=(1, 2, -1), heuristica=None):
    """
    Verifica se um mecanismo de procura encontra uma solução com a dimensão e o custo esperados.
    @param mec_proc: Mecanismo de procura a testar.
    @param dimensao: Número de passos esperado.
    @param custo: Custo esperado.
    @param incrementos: Incrementos do problema de contagem.
    @param heuristica: Heurística a utilizar, ou None na procura não informada.
    """
    problema = ProblemaContagem(0, VALOR_FINAL, incrementos)
    solucao = mec_proc.procurar(problema, heuristica) if heuristica else mec_proc.procurar(problema)

    assert solucao, type(mec_proc).__name__
    assert (solucao.dimensao, solucao.custo) == (dimensao, custo), type(mec_proc).__name__

if __name__ == "__main__":
    # Largura e profundidade iterativa dão o menor número de passos. Custo uniforme dá o menor custo
    teste_mecanismo(ProcuraLargura(), dimensao=5, custo=17)
    teste_mecanismo(ProcuraProfLim(9), dimensao=9, custo=27)
    teste_mecanismo(ProcuraProfIter(), dimensao=5, custo=20)
    teste_mecanismo(ProcuraCustoUnif(), dimensao=9, custo=9)

    # Sem o incremento -1, com o qual a procura em profundidade não termina
    teste_mecanismo(ProcuraProfundidade(), dimensao=5, custo=20, incrementos=(1, 2))

    # Na procura informada, só A* garante o menor custo
    teste_mecanismo(ProcuraSof(), dimensao=5, custo=17, heuristica=HeuristicaContagem())
    teste_mecanismo(ProcuraAA(), dimensao=9, custo=9, heuristica=HeuristicaContagem())

    print("\nTeste concluído com sucesso.\n")
