from abc import ABC
from .solucao import Solucao
from .no import No

class MecanismoProcura(ABC):
    """
    Classe abstrata que implementa um mecanismo genérico de procura para resolução de problemas.
    A resolução é modelada como uma árvore de nós, representando os estados intermediários da procura.
    
    Este modelo, designado árvore de procura, organiza a 
    informação gerada em cada passo de procura, relacionando cada nó com o seu antecessor e armazenando o seu estado, 
    bem como o operador que originou a transição.

    A gestão da procura é realizada através de uma fronteira, que armazena e organiza os nós ainda inexplorados.

    @author: Bruno Pereira
    """
    def __init__(self, fronteira):
        """
        Construtor da classe.
        Inicializa o mecanismo de procura com a fronteira de exploração pretendida, idealmente vazia.
        Fronteiras são construídas de acordo com diferentes arquiteturas, que afetarão o comportamento do mecanismo.
        @param fronteira: Fronteira de exploração (@see Fronteira).
        """
        self._fronteira = fronteira

    def _iniciar_memoria(self):
        """
        PROTECTED. Inicializa a estrutura de dados da fronteira. 
        """
        self._fronteira.iniciar()
    
    def _memorizar(self, no):
        """
        PROTECTED. Adiciona um nó à memória de dados da fronteira. 
        @param no: Nó a ser colocado na fronteira (@see No).
        """
        self._fronteira.inserir(no)
    
    def procurar(self, problema):
        """
        PUBLIC. Executa o algoritmo de procura para encontrar uma solução para o problema. 

        Verifica se o estado do nó sob análise corresponde ao objetivo (@see Problema#objectivo()).
        Se corresponder, o processo termina e é retornado o percurso. Caso contrário, esse estado é expandido,
        sendo gerados todos os estados sucessores por aplicação dos vários operadores possíveis.
        Se não existirem estados sucessores, o processo de procura termina com a indicação de que não existe solução.

        @param problema: Problema a ser resolvido.
        @return Solução encontrada (@see Solucao), ou None se nenhuma solução for encontrada.
        """
        self._iniciar_memoria()
        no = No(problema.estado_inicial)                # Encontra o nó inicial
        self._memorizar(no)                             # Adiciona o nó inicial à fronteira
        while not self._fronteira.vazia:                # Se a fronteira não estiver vazia,
            no = self._fronteira.remover()              # remove o primeiro nó da fronteira
            if problema.objectivo(no.estado):           # Verifica se o estado do nó é o objetivo
                return Solucao(no)                      # Caso seja, retorna a solução
            for no_sucessor in self._expandir(problema, no): # Expande o nó
                self._memorizar(no_sucessor)            # Memoriza o nó sucessor, coloca-o na fronteira
        return None                                     # Retorna 'None' caso a fronteira esteja vazia e não seja encontrada solução

    def _expandir(self, problema, no):
        """
        PROTECTED. Expande um nó e calcula a sua lista de sucessores.
        @param problema: Problema, que define os operadores (condições de transição entre estados).
        @param no: Nó que se pretende expandir.
        @return Lista de nós sucessores.
        """
        sucessores = []
        estado = no.estado                          # Armazena o estado correspondente ao nó
        for operador in problema.operadores:        # Para cada operador na lista de operadores definidos pelo problema,
            estado_suc = operador.aplicar(estado)   # é calculado o estado do nó sucessor, aplicando um operador sobre o estado atual
            if estado_suc is not None:              # Se o estado sucessor existir,
                custo = no.custo + operador.custo(estado, estado_suc) # o custo acumulado do nó sucessor é calculado
                no_sucessor = No(estado_suc, operador, no, custo) # é criado o nó sucessor definindo o estado, o operador responsável,
                                                                  # o nó antecessor e o custo acumulado
                sucessores.append(no_sucessor)      # É adicionado à lista de nós sucessores
        return sucessores
    
    @property    
    def nos_processados(self):
        """
        Retorna o número total de nós criados durante a última execução do algoritmo de procura.
        """
        return No.nos_criados
    
    @property    
    def nos_memoria(self):
        """
        Retorna o número máximo de nós que estiveram simultaneamente na memória durante a execução do algoritmo de procura.
        O valor é acumulado entre procuras do mesmo processo (@see No#nos_max_mem).
        """
        return No.nos_max_mem
