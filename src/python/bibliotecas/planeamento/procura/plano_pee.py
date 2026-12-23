from ..plano import Plano

class PlanoPEE(Plano):
    """
    Plano sequencial, constituído pelos passos de uma solução obtida por procura em espaço de estados.

    @author: Bruno Pereira
    """
    def __init__(self, solucao):
        """
        Construtor da classe.
        @param solucao: Solução a partir da qual o plano é construído (@see Solucao).
        """
        self.__passos = [passo for passo in solucao]

    def obter_accao(self, estado):
        """
        Retira do plano o próximo passo e devolve o operador correspondente.

        Cada passo só é válido no estado para o qual foi planeado. Se o estado atual do agente for outro (por exemplo, 
        após uma colisão), o plano está dessincronizado e não é devolvido um operador, o que leva o controlo a descartar 
        o plano e a replanear (@see ControloDelib).

        @param estado: Estado atual do agente.
        @return Operador a aplicar, ou None se o plano tiver terminado ou estiver dessincronizado.
        """
        if self.__passos:
            passo = self.__passos.pop(0)
            if passo.estado == estado:
                return passo.operador
    
    def mostrar(self, vista):
        """
        Apresenta os passos por executar, com um vetor por passo.
        @param vista: O objeto responsável pela visualização (@see VistaAmb).
        """
        if self.__passos:
            for passo in self.__passos:
                vista.mostrar_vector(passo.estado.posicao,
                                     passo.operador.ang)
    
    @property
    def dimensao(self):
        """
        Número de passos por executar.
        """
        return len(self.__passos)
