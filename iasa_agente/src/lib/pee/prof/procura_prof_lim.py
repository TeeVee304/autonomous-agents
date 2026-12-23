from .procura_prof import ProcuraProfundidade

class ProcuraProfLim(ProcuraProfundidade):
    """
    Classe que implementa o algoritmo de procura em profundidade limitada (Depth-Limited Search).
    Consultar '11-pee-2', slides 14 e 15; 'P3-iasa-proj', slide 9.

    Este mecanismo é uma variante da procura em profundidade, impondo um limite máximo na profundidade da árvore de procura. 

    Isso ajuda a evitar a exploração de caminhos infinitos em espaços de estados com ciclos e permite encontrar soluções dentro de
    uma determinada profundidade. Se uma solução não for encontrada dentro do limite, o algoritmo falha, 
    mesmo que uma solução exista a uma profundidade maior.
    """
    def __init__(self, prof_max):
        """
        Construtor da classe. Inicializa o algoritmo, invocando o construtor da superclasse.
        @param prof_max: A profundidade máxima permitida na árvore de procura (int).
        """
        super().__init__()
        self._prof_max = prof_max
    
    def _expandir(self, problema, no):
        """
        Expande um nó, gerando os seus sucessores apenas se a profundidade do nó
        for menor que o limite máximo de profundidade definido.

        @param problema: Problema que se pretende resolver.
        @param no: Nó que se pretende expandir.
        @return: Uma lista de nós sucessores (vazia se o limite de profundidade for atingido).
        """
        sucessores = []
        if no.profundidade < self.__prof_max:
            sucessores = super()._expandir(problema, no)
        return sucessores