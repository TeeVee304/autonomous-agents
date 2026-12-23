class ControloReact():
    """
    Classe que representa o controlo reativo.
    """
    def __init__(self, comportamento):
        self.__comportamento = comportamento
        
    def processar(self, percepcao): 
        accao = self.__comportamento.activar(percepcao) 
        return accao