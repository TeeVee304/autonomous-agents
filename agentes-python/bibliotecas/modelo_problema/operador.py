from abc import ABC, abstractmethod

class Operador(ABC):
    """
    Interface que descreve um operador. 
    Operadores representam acções que produzem transformações (transições) de estado.

    @author: Bruno Pereira
    """
    @abstractmethod
    def aplicar(self, estado):
        """
        Método abstrato que aplica o operador sobre um estado, transformando-o.
        @param estado: Estado sobre o qual o operador é aplicado.
        @return Estado resultante, ou None se o operador não for aplicável.
        """
        raise NotImplementedError
    
    @abstractmethod
    def custo(self, estado, estado_suc):
        """
        Método abstrato responsável pelo cálculo do custo total do percurso de transição entre dois estados.
        @param estado: Estado inicial.
        @param estado_suc: Estado pós-transição.
        @return Custo de transição.
        """
        raise NotImplementedError
