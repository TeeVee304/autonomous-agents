from .procura_prof_lim import ProcuraProfLim

class ProcuraProfIter(ProcuraProfLim):
    """
    Classe que implementa o algoritmo de procura em profundidade iterativa (Iterative Deepening Search).
    Consultar '11-pee-2', slides 16 e 17; 'P3-iasa-proj', slide 9.

    Este mecanismo executa uma série de procuras em profundidade limitada (@see ProcuraProfLim), 
    aumentando progressivamente o limite de profundidade a cada iteração. 
    
    Começa com um limite de profundidade baixo (por defeito, 5) e incrementa-o até que uma solução seja
    encontrada. A procura em profundidade iterativa combina os benefícios da procura em largura
    (encontra a solução mais superficial) com a eficiência de memória da procura em profundidade.
    """
    def __init__(self, prof_max_inicial = 5):
        """
        @param prof_max_inicial: A profundidade máxima para a primeira iteração da procura (int).
        """
        super().__init__(prof_max_inicial)

    def procurar(self, problema, inc_prof = 1, limite_prof = 5):
        """
        Realiza múltiplas procuras em profundidade limitada, começando com uma profundidade de 0 
        e incrementando-a em 'inc_prof' até atingir 'limite_prof'. Retorna a primeira solução encontrada.

        @param problema: Problema a ser resolvido.
        @param inc_prof: Incremento da profundidade máxima a cada iteração da procura (int, padrão é 1).
        @param limite_prof: Limite máximo de profundidade que se pretende alcançar durante as iterações da procura (int, padrão é 5).
        @return: Solução encontrada; 'None' se nenhuma solução for encontrada dentro do limite de profundidade.
        """
        for profundidade in range(0, limite_prof + 1, inc_prof):
            self._prof_max = profundidade
            solucao = super().procurar(problema)
            if solucao:
                return solucao
        return None
        """
        FIX: __prof_max : atributo privado -> protegido.
        FIX: Linha 'self._prof_max = limite_prof' -> 'self._prof_max = profundidade':
            O loop agora define self._prof_max para o valor atual de profundidade, 
            incrementando progressivamente o limite de busca (0, 1, 2, ..., até limite_prof).
        FIX: Adicionados valores padrão para inc_prof e limite_prof.
        """