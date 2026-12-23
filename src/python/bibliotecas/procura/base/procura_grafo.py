from abc import abstractmethod
from .mecanismo_procura import MecanismoProcura

class ProcuraGrafo(MecanismoProcura):
    """
    Classe abstrata que implementa um mecanismo de procura em grafo, permitindo a existência de ciclos no espaço de estados.

    Para evitar a exploração redundante de estados e a ocorrência de ciclos infinitos, mantém uma memória dos estados já explorados. 
    A decisão de manter um novo nó na fronteira é delegada ao método abstrato '_manter()', que deve ser implementado pelas 
    subclasses para definir a estratégia de controlo de estados repetidos.

    O espaço de estados é modelado como um grafo, onde os vértices (nós) representam os estados e as 
    arestas representam as transições entre eles.

    @author: Bruno Pereira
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
        Adiciona um nó à memória de dados da fronteira e regista o seu estado no dicionário de estados explorados.

        Ambas as operações só ocorrem se o método '_manter()' retornar True, indicando
        que o nó deve ser mantido para exploração futura. 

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
        @return 'True' se o nó deve ser mantido na fronteira, 'False' caso contrário.
        """
        raise NotImplementedError
    
    @property
    def nos_nao_repetidos(self):
        """
        Número de estados distintos gerados durante a procura.
        """
        return len(self._explorados)
