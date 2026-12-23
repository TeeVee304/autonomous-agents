from abc import ABC, abstractmethod

class ModeloPlan(ABC):
    """
    Interface que representa o modelo de planeamento. 
    Define os métodos necessários para um planeador interagir com a representação do mundo.

    @author: Bruno Pereira
    """
    @abstractmethod
    def obter_estado(self):
        """
        @return Estado: Estado atual do agente no mundo.
        """
        raise NotImplementedError
    
    @abstractmethod
    def obter_estados(self):
        """
        @return List<Estado>: Lista de todos os estados possíveis no modelo do mundo.
        """
        raise NotImplementedError
    
    @abstractmethod
    def obter_operadores(self):
        """
        @return List<Operador>: Lista de todos os operadores (ações) disponíveis no modelo do mundo.
        """
        raise NotImplementedError
