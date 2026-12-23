from abc import ABC, abstractmethod

class Comportamento(ABC):
    """
    Interface que define o funcionamento geral um comportamento.

    Um comportamento relaciona padrões de perceção com padrões de ação, encapsulando de forma modular um conjunto de reações para
    produzir um resultado específico.

    No caso geral, um comportamento pode ser composto por outros comportamentos, formando um comportamento composto.

    Por isso, existem dois tipos de comportamentos: reação (comportamento simples) e comportamento composto.
    """
    @abstractmethod
    def activar(self, percepcao):
        """
        Método abstrato que deverá ser implementado pelas suas subclasses. Define como um comportamento reage a uma percepção.
        @param percepcao: Informação percebida pelo agente.
        @return Accao: Uma ação correspondente à percepção analisada.
        """
        raise NotImplementedError