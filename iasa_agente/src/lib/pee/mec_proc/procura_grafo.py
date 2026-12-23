from abc import abstractmethod
from .mecanismo_procura import MecanismoProcura

class ProcuraGrafo(MecanismoProcura):
    """
    Classe abstrata que implementa um mecanismo de procura em grafo, permitindo a existência de ciclos no espaço de estados.

    Para evitar a exploração redundante de estados e a ocorrência de ciclos infinitos, mantém uma memória dos estados já explorados. 
    A decisão de manter um novo nó na fronteira é delegada ao método abstrato '_manter()', que deve ser implementado pelas 
    subclasses para definir a estratégia de controlo de estados repetidos.

    O espaço de estados é modelado como um grafo, onde os vértices (nós) representam os estados e as 
    arestas representam as transições entre eles. Consultar '10-pee-1', slide 5; '11-pee-2', slide 19.
    """
    def _iniciar_memoria(self):
        """
        Além de inicializar a fronteira de exploração através do método da superclasse,
        inicializa um dicionário para armazenar os estados já explorados.
        """
        super()._iniciar_memoria()
        self._explorados = {}

    def _memorizar(self, no):
        """
        Adiciona um nó à memória de dados da fronteira e marca-o como explorado.

        A colocação na fronteira só ocorre se o método '_manter()' retornar True, indicando
        que o nó deve ser mantido para exploração futura. 
        O estado do nó é sempre registado no dicionário de estados explorados para evitar explorações redundates.

        @param no: Nó a ser colocado na fronteira.
        """
        if self._manter(no): # SE for para manter o nó em memória...
            super()._memorizar(no)
            self._explorados[no.estado] = no

    @abstractmethod
    def _manter(self, no):
        """
        Método abstrato que determina se um nó deve ser mantido na fronteira para exploração.

        @param no: Nó, para avaliação.
        @return: 'True' se o nó deve ser mantido na fronteira; 'False' caso contrário.
        """
        raise NotImplementedError
    
    @property
    def nos_nao_repetidos(self):
        """
        Propriedade adicionada em momento de avaliação. Permite contar o número de estados não explorados.
        """
        return len(self._explorados)