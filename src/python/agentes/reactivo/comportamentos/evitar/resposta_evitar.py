from sae import Rodar
from bibliotecas.esquemas_reactivos.resposta import Resposta

class RespostaEvitar(Resposta):
    """
    Classe que representa uma resposta de evitação. Será utilizada, então, quando em resposta a um determinado estímulo, a ação mais
    indicada é o agente evitar algo.

    @author: Bruno Pereira
    """
    def activar(self, percepcao, intensidade): # intensidade = float
        """
        Ativa a resposta de evitação, chamada quando é detetado um obstáculo.

        Se o obstáculo estiver na direção atual do agente, a ação passa a ser rodar para a direção obtida com 'rodar()'. 
        A ação é devolvida pelo método 'activar' da superclasse 'Resposta'.

        @param percepcao: Informação recebida pelo agente.
        @param intensidade (float): Intensidade do estímulo detectado.
        @return Accao: Ação de rotação, ou None se não houver obstáculo na direção atual do agente.
        """
        dir_agente = percepcao.direccao
        if percepcao.contacto_obst(dir_agente):
            dir_resposta = dir_agente.rodar() # rodar() pertence à classe Direccao
            self._accao = Rodar(dir_resposta)
            return super().activar(percepcao, intensidade)
