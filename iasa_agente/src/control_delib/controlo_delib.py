from .modelo.modelo_mundo import ModeloMundo
from .mec_delib import MecDelib

class ControloDelib():
    """
    A classe ControloDelib define o raciocínio prático do agente.

    É responsável por coordenar os mecanismos de deliberação (raciocínio sobre fins) e planeamento (raciocínio sobre meios),
    bem como o modelo do mundo, para determinar as ações do agente ('13-arq-delib', slide 12).

    O controlo deliberativo implementa o ciclo de tomada de decisão e ação do agente. 
    """
    def __init__(self, planeador):
        """
        Construtor da classe.
        @param planeador: Planeador utilizado para gerar planos de ação (@see Planeador).
        """
        self.__planeador = planeador
        self.__modelo_mundo = ModeloMundo()
        self.__mec_delib = MecDelib(self.__modelo_mundo)
        self.__objetivos = None       # Objetivos do agente
        self.__plano = None           # Plano atual do agente

    def processar(self, percepcao):
        """
        Processa uma nova percepção do ambiente, determinando a ação a ser realizada pelo agente.
        
        Consultando o diagrama disponível no recurso 'P4-iasa-proj', slide 6, compreendemos a sequência de eventos:
        este método implementa o ciclo de tomada de decisão e ação do agente, que começa pela 
        a entrada da informação sensorial, a reconsideração das opções (caso o modelo do mundo tenha sofrido alterações), 
        a deliberação dos objetivos, o planeamento das ações e a execução do plano. 

        @param percepcao: Informação sensorial.
        @return A ação a ser realizada pelo agente.
        """
        self.__assimilar(percepcao)
        if self.__reconsiderar():
            self.__deliberar()
            self.__planear()
        return self.__executar()

    def __assimilar(self, percepcao):
        """
        Atualiza o modelo do mundo com base numa nova percepção do ambiente (@see ModeloMundo#actualizar).
        @param percepcao: Informação sensorial (@see Percepcao).
        """
        self.__modelo_mundo.actualizar(percepcao)

    def __reconsiderar(self):
        """
        Verifica se é necessário reconsiderar as opções (objetivos e planos) do agente.
        A reconsideração é necessária se o modelo do mundo foi alterado ou se o agente não possui um plano. 
        @return True se for necessário reconsiderar; False caso contrário.
        """
        return self.__modelo_mundo.alterado or not self.__plano

    def __deliberar(self):
        """
        Realiza o processo de deliberação para gerar os objetivos do agente.
        """
        self.__objetivos = self.__mec_delib.deliberar()
    
    def __planear(self):
        """
        Realiza o processo de planeamento para gerar um plano de ação para o agente.
        """
        if self.__objetivos:
            self.__plano = self.__planeador.planear(self.__modelo_mundo, self.__objetivos)
        else:
            self.__plano = None
    
    def __executar(self):
        """
        Executa o próximo passo do plano de ação do agente.
        @return Ação a ser realizada pelo agente (@see Accao).
        """
        if self.__plano:
            estado_agente = self.__modelo_mundo.obter_estado()
            operador = self.__plano.obter_accao(estado_agente)
            if operador:
                return operador.accao
            else:
                self.__plano = None
    
    def mostrar(self, vista):
        """
        Mostra o estado atual do agente, o modelo do mundo, o plano de ação e os objetivos do agente numa representação visual.
        @param vista: O objeto responsável pela visualização (@see VistaAmb).
        """
        vista.limpar()
        self.__modelo_mundo.mostrar(vista)
        if self.__plano:
            self.__plano.mostrar(vista)
        if self.__objetivos:
            for objetivo in self.__objetivos:
                vista.marcar_posicao(objetivo.posicao)