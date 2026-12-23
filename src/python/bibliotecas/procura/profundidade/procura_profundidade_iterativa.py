from .procura_profundidade_limitada import ProcuraProfLim

class ProcuraProfIter(ProcuraProfLim):
    """
    Classe que implementa o algoritmo de procura em profundidade iterativa (Iterative Deepening Search).

    Este mecanismo executa uma série de procuras em profundidade limitada (@see ProcuraProfLim), 
    aumentando progressivamente o limite de profundidade a cada iteração. 
    
    Começa com um limite de profundidade de 0 e incrementa-o até que uma solução seja encontrada ou 
    que o limite máximo seja atingido. A procura em profundidade iterativa combina os benefícios da procura em largura
    (encontra a solução mais superficial) com a eficiência de memória da procura em profundidade.

    @author: Bruno Pereira
    """
    def __init__(self, prof_max_inicial = 5):
        """
        @param prof_max_inicial: Valor inicial da profundidade máxima (int). 
                                 Não afeta 'procurar()', que redefine o limite em cada iteração.
        """
        super().__init__(prof_max_inicial)

    def procurar(self, problema, inc_prof = 1, limite_prof = 5):
        """
        Realiza múltiplas procuras em profundidade limitada, começando com uma profundidade de 0 
        e incrementando-a em 'inc_prof' até atingir 'limite_prof'. Retorna a primeira solução encontrada.

        @param problema: Problema a ser resolvido.
        @param inc_prof: Incremento da profundidade máxima a cada iteração da procura (int, padrão é 1).
        @param limite_prof: Limite máximo de profundidade que se pretende alcançar durante as iterações da procura (int, padrão é 5).
        @return Solução encontrada, ou 'None' se nenhuma solução for encontrada dentro do limite de profundidade.
        """
        for profundidade in range(0, limite_prof + 1, inc_prof):
            self._prof_max = profundidade
            solucao = super().procurar(problema)
            if solucao:
                return solucao
        return None
