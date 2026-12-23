from bibliotecas.modelo_problema.estado import Estado

class EstadoContagem(Estado):
    """
    Estado do problema de contagem, definido por um número inteiro.

    @author: Bruno Pereira
    """
    def __init__(self, valor):
        """
        Construtor da classe.
        @param valor: Valor da contagem.
        """
        self.valor = valor

    def id_valor(self):
        """
        @return int: Valor da contagem, que serve de identificador do estado.
        """
        return self.valor
