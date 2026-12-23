class No:
    """
    Classe que representa um nó da árvore de procura.
    
    Cada nó encapsula um estado (@see Estado), a ação (operador (@see Operador)) que levou a esse estado,
    nó antecessor na árvore de procura (@see MecanismoProcura) e o custo acumulado para alcançar este nó.
    Para algoritmos de procura informada, pode também armazenar um valor de prioridade. 

    O processo de procura explora o espaço de estados, onde cada nó corresponde a um estado e as transições 
    entre estados são definidas pelos operadores do problema.
    
    Um nó ABERTO foi gerado, mas não expandido. Um nó FECHADO, no entanto, foi já expandido.

    @author: Bruno Pereira
    """
    nos_criados = 0     # Número total de nós gerados.
    nos_eliminados = 0  # Número total de nós removidos da memória.
    nos_max_mem = 0     # Número máximo de nós que estiveram simultaneamente na memória. Não é reposto entre procuras.

    def __init__(self, estado, operador = None, antecessor = None, custo = 0.0, prioridade = 0):
        """
        Construtor da classe. Incrementa o contador de nós criados e atualiza o número máximo de nós em memória.

        @param estado: Estado do problema representado pelo nó.
        @param operador: Operador que levou ao estado atual a partir do estado do antecessor, ou 'None' no nó raiz.
        @param antecessor: Nó precedente na árvore de procura, ou 'None' no nó inicial.
        @param custo: Custo acumulado desde a raiz até este nó.
        @param prioridade: Prioridade deste nó para algoritmos de procura informada (@see ProcuraInformada).
        """
        self.__estado = estado
        self.__operador = operador 
        self.__antecessor = antecessor
        self.__custo = custo 
        self.__prioridade = prioridade
        if (not antecessor):
            self.__profundidade = 0                         # Raiz
            No.nos_criados = 0                              # Reinicia a contagem dos nós criados
            No.nos_eliminados = 0                           # Reinicia a contagem dos nós eliminados
        else:
            self.__profundidade = antecessor.profundidade + 1

        No.nos_criados += 1
        nos_mem = No.nos_criados - No.nos_eliminados    # Variável auxiliar para cálculo do máximo de nós em memória
        No.nos_max_mem = max(No.nos_max_mem, nos_mem)   # Atualiza o máximo, se este tiver sido ultrapassado

    def __del__(self): 
        """
        Destrutor (ou finalizador) da classe. Incrementa o contador de nós eliminados quando uma instância é removida da memória.
        """
        No.nos_eliminados += 1

    def __lt__(self, value):
        """
        Comparador da classe. Define a operação 'less than'/'menor que' entre nós, baseada na sua prioridade.
        Utilizado para cálculo de priority queues em mecanismos de procura informada.

        @param value: Outra instância da classe No para comparar.
        @return 'True' se a prioridade deste nó for menor que a do nó 'value', 'False' caso contrário.
        """
        return self.prioridade < value.prioridade

    @property
    def estado(self):
        """
        Estado do problema representado pelo nó.
        """
        return self.__estado
    
    @property    
    def operador(self):
        """
        Operador que gerou o estado atual a partir do estado do nó antecessor.
        """
        return self.__operador
    
    @property
    def antecessor(self):
        """
        Nó que precedeu o atual na árvore de procura.
        """
        return self.__antecessor
   
    @property
    def custo(self):
        """
        Custo total do caminho desde o nó inicial até ao atual.
        """
        return self.__custo
        
    @property
    def profundidade(self):
        """
        Profundidade deste nó na árvore de procura (distância da raiz).
        """
        return self.__profundidade
    
    @property
    def prioridade(self):
        """
        Prioridade atribuída a este nó (em priority queues).
        """
        return self.__prioridade
    
    @prioridade.setter
    def prioridade(self, valor):
        """
        Define a prioridade deste nó.
        Utilizado por algoritmos de procura informada para orientar a exploração.

        @param valor: O novo valor de prioridade.
        """
        self.__prioridade = valor
