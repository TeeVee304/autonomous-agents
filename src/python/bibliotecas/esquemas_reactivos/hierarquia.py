from .comportamento_composto import ComportComp

class Hierarquia(ComportComp):
    """
    Classe que representa o mecanismo de seleção de ação num comportamento composto por "Hierarquia",
    em que os comportamentos estão organizados em uma estrutura fixa de supressão e substituição.

    A prioridade é definida pela ordem dos comportamentos internos na lista recebida pelo construtor. 
    O primeiro a gerar uma ação suprime os restantes. O atributo 'prioridade' das ações não é considerado (@see Prioridade).

    @author: Bruno Pereira
    """
    def seleccionar_accao(self, accoes): 
        """
        Seleciona a primeira ação da lista.
        @param accoes: Lista de ações propostas, pela ordem dos comportamentos internos.
        @return Accao: Ação selecionada, ou None se a lista estiver vazia.
        """
        if accoes:
            return accoes[0]
