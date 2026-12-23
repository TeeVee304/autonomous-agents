from abc import ABC, abstractmethod

class Avaliador(ABC):
    """
    Interface para definição de um avaliador ('12-pee-3', slide 2).

    Um avaliador permite estimar a "desejabilidade" de cada nó na resolução de um problema, 
    para que sejam expandidos primeiro os nós de maior prioridade (@see No#prioridade). 

    A função 'f(n)' representa uma estimativa do custo da solução através do nó 'n' ('11-pee-2', slide 18). 
    Quanto menor o valor de 'f(n)', mais promissor o nó é considerado.
    Cada especialização de Avaliador vai definir a sua própria função 'f(n)'.

    Os avaliadores são utilizados para gerir a fila de prioridade na procura Best-First (@see ProcuraMelhorPrim),
    onde a fronteira de exploração é ordenada pelos valores de 'f(n)' (@see FronteiraPrioridade).
    """
    @abstractmethod
    def prioridade(self, no):
        """
        Calcula a prioridade de um nó. Deverá ser implementado pelas subclasses.
        @param no: Nó sujeito a avaliação.
        @return: Valor de prioridade do nó (float).
        """
        raise NotImplementedError