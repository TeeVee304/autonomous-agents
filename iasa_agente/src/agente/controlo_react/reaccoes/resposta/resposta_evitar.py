from sae import Rodar
from ecr.resposta import Resposta

class RespostaEvitar(Resposta):
    """
    Classe que representa uma resposta de evitação. Será utilizada, então, quando em resposta a um determinado estímulo, a ação mais
    indicada é o agente evitar algo.
    """
    def activar(self, percepcao, intensidade): # intensidade = float
        """
        Ativa a resposta de evitação com base na informação sensorial recebida e na intensidade do estímulo.

        Este método é chamado quando um estímulo associado à presença de um obstáculo é detetado.
        Pretende-se que, ao identificar um obstáculo na direção atual do agente, este deverá executar uma ação evasiva, 
        no caso, uma mudança de direção.

        O método funciona do seguinte modo:
        1. Obtém a direção atual do agente.
        2. Verifica se há um obstáculo na direção atual usando o método 'contacto_obst'.
        3. Se houver obstáculo, calcula uma nova direção usando o método 'rodar()' sobre a direção atual 
        (ou seja, selecionando uma diferente).
        4. Define a ação da resposta como uma instância de 'Rodar', com a nova direção.
        5. Chama o método 'activar' da superclasse 'Resposta', que efetivamente retorna a ação.

        @param percepcao: Informação recebida pelo agente.
        @param intensidade (float): Intensidade do estímulo detectado.
        @return Accao: Ação associada à resposta.
        """
        dir_agente = percepcao.direccao
        if percepcao.contacto_obst(dir_agente):
            dir_resposta = dir_agente.rodar() # rodar() pertence à classe Direccao
            self._accao = Rodar(dir_resposta)
            return super().activar(percepcao, intensidade)