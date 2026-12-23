from abc import ABC, abstractmethod

class Comportamento(ABC):
    """
    Interface que define o funcionamento geral de um comportamento.

    Um comportamento relaciona padrões de perceção com padrões de ação, encapsulando de forma modular um conjunto de reações para
    produzir um resultado específico.

    Pode ser simples (reação) ou composto por outros comportamentos.

    @author: Bruno Pereira
    """
    @abstractmethod
    def activar(self, percepcao):
        """
        Método abstrato que deverá ser implementado pelas suas subclasses. Define como um comportamento reage a uma percepção.
        @param percepcao: Informação percebida pelo agente.
        @return Accao: Uma ação correspondente à percepção analisada.
        """
        raise NotImplementedError
