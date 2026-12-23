from abc import ABC, abstractmethod

class Problema(ABC):
    """
    Classe abstrata que representa o modelo do problema, servindo de suporte para o raciocínio automático.

    Um problema é representado através de estruturas simbólicas mantidas na memória do sistema com a 
    informação necessária para resolver o problema.
    
    Na sua representação participam três componentes:
        Estado - Representa uma situação (configuração) na resolução de um problema. Identificação única.
        Operador - Representa uma acção (transformação de estado).
        Objetivo - Estado final pretendido pretendido.
    """
    def __init__(self, estado_inicial, operadores):
        self.__estado_inicial = estado_inicial
        self.__operadores = operadores
    
    @abstractmethod
    def objectivo(self, estado):
        """
        Método abstrato que verifica se o estado recebido como argumento é um desfecho pretendido do problema.

        Os "estados objetivo" são únicos a cada problema, pelo que a função terá que ser implementada pela classe filha.
        @param estado
        @return True se o estado em questão fôr final, false caso contrário.
        """
        raise NotImplementedError

    """
    NOTE: Uma vez que os atributos da classe 'estado_inicial' e 'operadores' read-only, é recomendada a utilização de métodos getter.
    A palavra-chave @property, então, permite o acesso ao método como se fosse um atributo, sem necessitar de parênteses.
    """
    @property
    def estado_inicial(self):
        return self.__estado_inicial
    
    @property
    def operadores(self):
        return self.__operadores