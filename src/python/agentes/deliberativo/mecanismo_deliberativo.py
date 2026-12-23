from sae import Elemento

class MecDelib():
    """
    A classe MecDelib representa o mecanismo de deliberação do agente.

    É responsável por gerar os objetivos do agente, ou seja, os estados que o agente
    deve atingir para cumprir a sua finalidade.

    Os objetivos são gerados com base no modelo interno do mundo do agente (@see ModeloMundo). 

    @author: Bruno Pereira
    """
    def __init__(self, modelo_mundo):
        """
        Construtor da classe.
        @param modelo_mundo: Modelo do mundo utilizado pelo mecanismo de deliberação. 
        """
        self.__modelo_mundo = modelo_mundo

    def deliberar(self):
        """
        Realiza o processo de deliberação para gerar os objetivos do agente.
        De seguida, ordena a lista de objetivos por critério de prioridade de objetivos mais próximos.
        @return Lista de estados que representam os objetivos do agente, ou None se não existirem alvos.
        """
        objetivos = self.__gerar_objetivos()
        if objetivos:
            return self.__selecionar_objetivos(objetivos)
    
    def __gerar_objetivos(self):
        """
        Gera a lista de objetivos do agente.
        Neste caso, os objetivos são os estados do mundo que contêm um elemento do tipo ALVO.
        @return Lista de objetivos.      
        """
        return [estado for estado in self.__modelo_mundo.obter_estados()         # Obtém os estados do modelo do mundo
                if self.__modelo_mundo.obter_elemento(estado) == Elemento.ALVO]  # Mantém apenas os que contêm um alvo
        

    def __selecionar_objetivos(self, objetivos):
        """
        Seleciona os objetivos a serem seguidos pelo agente, ordenando-os por prioridade.
        Neste caso, a prioridade é determinada pela distância euclidiana do objetivo ao estado atual do agente, 
        por ordem crescente.

        O método sort() ordena os estados pelo valor que a função do argumento key devolve, neste caso a distância.

        @param objetivos: Lista de objetivos a serem selecionados.
        @return Lista de objetivos selecionados e ordenados por prioridade.
        """
        objetivos.sort(key=self.__modelo_mundo.distancia)
        return objetivos # sort() ordena a própria lista e devolve None
