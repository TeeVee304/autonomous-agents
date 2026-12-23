from ecr.estimulo import Estimulo

class EstimuloObst(Estimulo):
    """
    Classe que representa um estímulo com direção associada.

    A intensidade do estímulo depende do contacto com um elemento obstáculo.

    Fix: 
        Variável intensidade existia apenas por omissão.
    """
    def __init__(self, direccao, intensidade = 1):
        """
        Construtor da classe EstimuloObst.

        @param direccao: Direção na qual o estímulo será detectado (NORTE, SUL, ESTE, OESTE).
        @param gama: Intensidade do estímulo. O seu valor padrão é 1.
        """
        self.__direccao = direccao
        self.__intensidade = intensidade

    def detetar(self, percepcao):
        return self.__intensidade if percepcao.contacto_obst(self.__direccao) else 0