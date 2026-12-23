from abc import ABC, abstractmethod

class Problema(ABC):
    """
    Classe abstrata que representa o modelo do problema, servindo de suporte para o raciocínio automático.

    Um problema é representado através de estruturas simbólicas mantidas na memória do sistema com a 
    informação necessária para resolver o problema.
    
    É definido por um estado inicial, pelos operadores que transformam um estado noutro e pelo estado final pretendido (objetivo).

    @author: Bruno Pereira
    """
    def __init__(self, estado_inicial, operadores):
        """
        Construtor da classe.
        @param estado_inicial: Estado a partir do qual se inicia a resolução do problema.
        @param operadores: Lista de operadores disponíveis.
        """
        self.__estado_inicial = estado_inicial
        self.__operadores = operadores
    
    @abstractmethod
    def objectivo(self, estado):
        """
        Método abstrato que verifica se o estado recebido como argumento é um desfecho pretendido do problema.

        Os "estados objetivo" são únicos a cada problema, pelo que a função terá que ser implementada pela classe filha.
        @param estado: Estado a verificar.
        @return True se o estado em questão for final, False caso contrário.
        """
        raise NotImplementedError

    @property
    def estado_inicial(self):
        """
        Estado inicial do problema (apenas leitura).
        """
        return self.__estado_inicial
    
    @property
    def operadores(self):
        """
        Lista de operadores disponíveis (apenas leitura).
        """
        return self.__operadores
