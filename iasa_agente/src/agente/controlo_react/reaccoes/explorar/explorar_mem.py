from sae import Avancar
from ecr.comportamento import Comportamento
from ecr.resposta import Resposta

class ExplorarMem(Comportamento):
    """
    Classe que representa um comportamento exploratório com memória.

    Este comportamento é uma variação do "Explorar", mas com a adição de memória sobre posições e direções já visitadas.
    O objetivo é evitar que o agente repita movimentos por locais já explorados recentemente.

    A memória é limitada a um número máximo de situações armazenadas (posição + direção). 
    Se a situação atual ainda não tiver sido visitada, o agente avança. Caso contrário, nenhuma ação é retornada, 
    ou seja, executada (None).
    
    @param dim_max_mem: Número máximo de situações que a memória pode armazenar (padrão: 100).
    """
    def __init__(self, dim_max_mem = 100):
        self._dim_max_mem = dim_max_mem
        self._memoria = []
        self._resposta = Resposta(Avancar())

    """
    Ativa o comportamento com base na informação sensorial recebida.

    Uma situação é composta pela posição e direção atuais do agente. 
    Se a situação ainda não tiver sido registada na memória, ela é adicionada.
    Caso a memória atinja o limite de espaço, a situação mais antiga é descartada (FIFO).
    Apenas em situações "novas" o agente executa a ação de avançar.

    @param percepcao: Estado atual percebido pelo agente, contendo posição e direção.
    @return Accao: Ação de avançar, se a situação for nova. Caso contrário, None.
    """
    def activar(self, percepcao):
        situacao = {percepcao.posicao, percepcao.direccao}
        if situacao not in self._memoria:
            self._memoria.append(situacao)
            if len(self._memoria) > self._dim_max_mem:
                self._memoria.pop(0)
            return self._resposta.activar(percepcao)