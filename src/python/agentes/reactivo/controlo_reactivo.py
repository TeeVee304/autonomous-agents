class ControloReact():
    """
    Classe que representa o controlo reativo. Delega o processamento das perceções num comportamento.

    @author: Bruno Pereira
    """
    def __init__(self, comportamento):
        """
        Construtor da classe.
        @param comportamento: Comportamento de topo do agente (@see Comportamento).
        """
        self.__comportamento = comportamento
        
    def processar(self, percepcao): 
        """
        Ativa o comportamento com a perceção recebida.
        @param percepcao: Informação sensorial recebida pelo agente.
        @return Accao: Ação a realizar, ou None se nenhuma reação for ativada.
        """
        accao = self.__comportamento.activar(percepcao) 
        return accao
