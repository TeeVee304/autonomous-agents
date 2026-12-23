from .comport_comp import ComportComp

class Prioridade(ComportComp):
    """
    Classe que representa o mecanismo de seleção de ação num comportamento composto por "Prioridade",
    em que as respostas são selecionadas com base numa prioridade associada, que pode variar ao longo da execução.

    @param accoes: Lista de ações propostas pelos comportamentos internos.
    @return Accao: Ação com a maior prioridade.
    """
    def seleccionar_accao(self, accoes):
        """
        O argumento 'key=lambda accao: accao.prioridade' define um critério de comparação:
            - Para cada elemento 'accao' na lista, a função anónima 'lambda' extrai o valor 'accao.prioridade'.
            - 'max()' então seleciona a ação cujo atributo 'prioridade` tem o maior valor.

        Funções anónimas: 
            Em Python, uma função anónima é uma função que não precisa ser definida com um nome explícito. 
            Essas funções são criadas usando a palavra-chave lambda. Seguem a síntaxe -> lambda argumentos: expressão.
        """
        if accoes:
            return max(accoes, key=lambda accao: accao.prioridade)