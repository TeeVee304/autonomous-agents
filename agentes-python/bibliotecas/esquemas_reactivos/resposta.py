class Resposta:
    """
    Classe que representa uma resposta a um estímulo detectado.
    
    Uma resposta define uma ação a ser tomada com base num estímulo e sua intensidade.

    @author: Bruno Pereira
    """
    def __init__(self, accao = None):
        """
        Construtor da classe.
        @param accao: Ação que motiva esta resposta.
        """
        self._accao = accao

    def activar(self, percepcao, intensidade = 0.0):
        """
        Método que ativa a resposta com base na percepção e intensidade do estímulo.
        
        Se o agente percecionar algo de relevância, a prioridade da ação associada é ajustada de acordo com a intensidade do estímulo.
        @param percepcao: Informação recebida pelo agente.
        @param intensidade (float): Intensidade do estímulo detectado.
        @return Accao: Ação associada à resposta.
        """
        if percepcao is not None:
            self._accao.prioridade = intensidade
            return self._accao