from bibliotecas.esquemas_reactivos.estimulo import Estimulo

class EstimuloObst(Estimulo):
    """
    Classe que representa um estímulo com direção associada.

    A intensidade do estímulo depende do contacto com um elemento obstáculo.

    @author: Bruno Pereira
    """
    def __init__(self, direccao, intensidade = 1):
        """
        Construtor da classe EstimuloObst.

        @param direccao: Direção na qual o estímulo será detectado (NORTE, SUL, ESTE, OESTE).
        @param intensidade: Intensidade do estímulo em caso de contacto. O seu valor padrão é 1.
        """
        self.__direccao = direccao
        self.__intensidade = intensidade

    def detetar(self, percepcao):
        """
        Verifica se o agente está em contacto com um obstáculo na direção associada ao estímulo.
        @param percepcao: Informação sensorial recebida pelo agente.
        @return Intensidade do estímulo, ou 0 se não houver contacto.
        """
        return self.__intensidade if percepcao.contacto_obst(self.__direccao) else 0
