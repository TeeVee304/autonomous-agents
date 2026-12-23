from .comportamento_composto import ComportComp

class Prioridade(ComportComp):
    """
    Classe que representa o mecanismo de seleção de ação num comportamento composto por "Prioridade",
    em que as respostas são selecionadas com base numa prioridade associada, que pode variar ao longo da execução.

    @author: Bruno Pereira
    """
    def seleccionar_accao(self, accoes):
        """
        Seleciona a ação cujo atributo 'prioridade' tem o maior valor.
        @param accoes: Lista de ações propostas pelos comportamentos internos.
        @return Accao: Ação com a maior prioridade, ou None se a lista estiver vazia.
        """
        if accoes:
            return max(accoes, key=lambda accao: accao.prioridade)
