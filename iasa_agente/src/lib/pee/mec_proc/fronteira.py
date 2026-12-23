from abc import ABC, abstractmethod

class Fronteira(ABC):
    """
    Classe abstrata que define uma fronteira de exploração genérica. 
    A fronteira é mantida em memória como uma lista de nós (abertos). 
    Estes nós representam os estados que ainda não foram explorados.

    NOTE: No modelo de árvore de procura (@see MecanismoProcura), a fronteira é constituida pelas "folhas" da árvore, 
    ou seja, pelos nós nas extremidades do esquema. Para consulta de um exemplo visual, ver documento '10-pee-1', slide 7.
    """
    def __init__(self):
        """
        Construtor da classe.
        Inicializa a fronteira de exploração.
        """
        self.iniciar()

    def iniciar(self):
        """
        PUBLIC. Inicia a fronteira de exploração como uma lista de nós vazia.
        Existe para evitar redundâncias de código na configuração 'a posteriori' de fronteiras.
        """
        self._nos = []
    
    @abstractmethod
    def inserir(self, no):
        """
        PUBLIC. Adiciona um nó à fronteira de exploração.
        Este método deve ser implementado pelas subclasses para definir a organização dos nós inseridos.
        """
        raise NotImplementedError
    
    def remover(self):
        """
        PUBLIC. Remove o elemento no índice 0 da lista de nós da fronteira.
        @return Nó removido no índice 0.
        """
        return self._nos.pop(0)
    
    @property
    def vazia(self):
        """
        Condição que verifica se a fronteira está vazia. 
        Definida como 'false' se a fronteira de exploração armazenar nós, 'true' caso contrário.
        """
        return len(self._nos) == 0