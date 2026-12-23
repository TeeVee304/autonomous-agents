from abc import ABC, abstractmethod

class Estado(ABC):
    """
    Classe abstrata que descreve um estado. 

    Representa uma situação (configuração) na resolução de um problema. Identificação única.

    @author: Bruno Pereira
    """
    @abstractmethod
    def id_valor(self):
        """
        Método abstrato que trata da identificação de um estado. Deverá ser implementado pelas subclasses.
        """
        raise NotImplementedError
    
    def __hash__(self):
        """
        Cria um hash code para o estado com base no seu número de identificação.
        """
        return self.id_valor()
    
    def __eq__(self, other):
        """
        Método que compara duas instâncias da classe Estado, verificando se são idênticas. [==]

        A comparação será efetuada apenas se ambos os objetos forem instâncias de 'Estado'.
        @param other: Estado com o qual este será comparado.
        @return True se as duas instâncias possuírem o mesmo identificador, False caso contrário. 
                É None se 'other' não for um Estado.
        """
        if isinstance(other, Estado):
            return self.__hash__() == other.__hash__()
