from .avaliador import Avaliador

class AvaliadorCustoUnif(Avaliador):
    """
    Classe que representa um mecanismo de avaliação para procura de custo uniforme ('11-pee-2', slide 19).

    A função de avaliação é 'f(n) = g(n)', onde 'g(n)' representa o custo acumulado desde o nó inicial até ao nó 'n'.

    Nesta estratégia, pretende-se que os nós com menor custo de caminho sejam explorados primeiro, 
    o que garante encontrar a solução com o menor custo de caminho (@see ProcuraCustoUnif).
    """
    def prioridade(self, no):
        """
        Retorna a prioridade do nó. Neste algoritmo, equivale ao valor de custo acumulado do nó (@see No#custo).
        """
        return no.custo