from abc import ABC, abstractmethod

class Plano(ABC):
    """
    Interface; produto do processo de racíocinio que define a sequência ou política de ações a serem seguidas por um agente.
    """
    @abstractmethod
    def obter_accao(self, estado):
        """
        Retorna a ação a ser executada para um determinado estado.
        @param estado: Estado atual do mundo para o qual a ação é solicitada.
        @return: Operador que representa a ação recomendada para o estado.
        """
        raise NotImplementedError
    
    @abstractmethod 
    def mostrar(self, vista):
        """
        Apresenta o plano de forma visual.
        @param vista: Um objeto VistaAmb utilizado para renderizar o plano.
        """
        raise NotImplementedError