from .passo_solucao import PassoSolucao

class Solucao:
    """
    Classe que define uma solução encontrada para um problema (@see Problema). 
    Para abstração da arquitetura, consultar 'P3-iasa-proj', slide 5.

    A solução de um problema corresponde a uma sequência de estados e operadores, ou seja, um percurso no
    espaço de estados, que liga um estado inicial a um estado objectivo.
    """
    def __init__(self, no_final):
        """
        Construtor da classe. Constrói a sequência de passos, retrocedendo do nó de objetivo (final) até ao nó raíz (inicial).

        @param no_final: Nó da árvore de procura que representa o estado de objetivo.
        """
        self.__no_final = no_final
        self.__passos = []

        no = no_final
        while no.antecessor:
            passo = PassoSolucao(no.antecessor.estado, no.operador)
            self.__passos.insert(0, passo)
            no = no.antecessor

    def __iter__(self):
        """
        Método que permite que a classe 'Solucao' seja iterável.

        Para o efeito, recorremos a iter(), uma função interna do Python que retorna o iterador de um objeto.
        Um iterador é um objeto que sabe "percorrer" os elementos de uma coleção (como uma lista), um a um.

        @return: Iterador dos passos da solução.
        """
        return iter(self.__passos)
    
    def __getitem__(self, index):
        """
        Método que permite que objetos da classe 'Solucao' se comportem como listas, 
        permitindo acesso aos elementos com índices.

        @param index: Índice da lista de passos a que se pretende aceder.
        @return: Passo da solução pertencente ao índice indicado.
        """
        return self.__passos[index]
        
    @property
    def dimensao(self):
        """
        Descreve o número de passos tomados desde o nó inicial até ao nó final.
        @return: O número de passos (int).
        """
        return self.__no_final.profundidade
    
    @property
    def custo(self):
        """
        Descreve o custo acumulado desde a raíz até ao nó final.
        @return: Custo total (double).
        """
        return self.__no_final.custo