from abc import abstractmethod

from .comportamento import Comportamento

class ComportComp(Comportamento):
    """
    Classe abstrata que define um comportamento composto por outros comportamentos.

    Requer um mecanismo de selecção de acção para determinar a acção a realizar em função das respostas dos vários comportamentos internos.
    Não herda explicitamente de ABC, uma vez que já o faz através de Comportamento.

    @author: Bruno Pereira
    """
    def __init__(self, comportamentos):
        """
        Construtor da classe.
        @param comportamentos: Lista de comportamentos internos.
        """
        self.__comportamentos = comportamentos

    def activar(self, percepcao):
        """
        Adquire as respostas dos vários comportamentos internos à informação recebida e seleciona uma ação.
        @param percepcao: informação recebida pelo agente.
        @return Accao: Ação selecionada. 'None' caso nenhum comportamento seja ativado.
        """
        accoes = []
        for comportamento in self.__comportamentos:
            accao = comportamento.activar(percepcao)
            if accao is not None:
                accoes.append(accao)
        if accoes:
            return self.seleccionar_accao(accoes)
    
    @abstractmethod
    def seleccionar_accao(self, accoes):
        """
        Mecanismo de seleção para determinar a ação a realizar em função das respostas dos vários comportamentos internos.
        Deve ser implementado por subclasses para definir a lógica de escolha entre múltiplas ações possíveis.
        @param accoes: Lista de ações propostas pelos comportamentos internos.
        @return Accao: Ação selecionada.
        """
        raise NotImplementedError
