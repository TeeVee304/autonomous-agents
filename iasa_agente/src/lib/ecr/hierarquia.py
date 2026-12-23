from .comport_comp import ComportComp

class Hierarquia(ComportComp):
    """
    Classe que representa o mecanismo de seleção de ação num comportamento composto por "Hierarquia",
    em que os comportamentos estão organizados em uma estrutura fixa de supressão e substituição.

    Como as ações não podem ser executadas em paralelo devido a possíveis interferências,
    cada ação recebe um valor de prioridade. Dessa forma, a ação com maior prioridade será selecionada para execução.

    Neste sistema, por defeito, a lista de ações está organizada em ordem decrescente de prioridade.
    Isto deve-se ao facto de que os primeiros comportamentos ativados são aqueles associados aos estímulos mais intensos.
    Assim, a ação no primeiro lugar da fila é sempre a de maior prioridade.
    """
    def seleccionar_accao(self, accoes): 
        if accoes:
            return accoes[0]