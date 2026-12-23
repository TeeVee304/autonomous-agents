from abc import ABC, abstractmethod

class Estimulo(ABC):
    """
    Interface que representa um estímulo detectado pelo agente.
    
    Um estímulo é uma informação derivada da percepção do ambiente e pode influenciar as respostas do agente.

    @author: Bruno Pereira
    """
    @abstractmethod
    def detetar(self, percepcao):
        """
        Método abstrato para averiguar a intensidade de um estímulo com base numa perceção sensorial.
        @param percepcao: informação recebida pelo agente.
        @return float: Intensidade do estímulo.
        """
        raise NotImplementedError