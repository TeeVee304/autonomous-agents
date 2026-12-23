"""
Exemplo de um Processo de Decisão de Markov num ambiente linear com sete posições.

As posições 1 e 7 são terminais. Alcançar a posição 1 tem recompensa -1 e alcançar a posição 7 tem recompensa 1.

    python -m exemplos.ambiente_7x1
"""
from bibliotecas.decisao_markov.modelo_pdm import ModeloPDM
from bibliotecas.decisao_markov.pdm import PDM

class ModeloAmbiente7x1(ModeloPDM):
    """
    Modelo do ambiente 7x1. O agente desloca-se uma posição para a esquerda ('<') ou para a direita ('>').

    As transições são determinísticas e definidas em tabelas, indexadas por (estado, ação, estado sucessor).

    @author: Bruno Pereira
    """
    def __init__(self):
        """
        Construtor da classe. Define os estados, as ações, as transições e as recompensas.
        """
        self.__S = [1, 2, 3, 4, 5, 6, 7]
        self.__A = ['<', '>']
        self.__T = {
            (1, '<', 1): 0, (1, '>', 2): 0,
            (2, '<', 1): 1, (2, '>', 3): 1,
            (3, '<', 2): 1, (3, '>', 4): 1,
            (4, '<', 3): 1, (4, '>', 5): 1,
            (5, '<', 4): 1, (5, '>', 6): 1,
            (6, '<', 5): 1, (6, '>', 7): 1,
            (7, '<', 6): 0, (7, '>', 7): 0 
            }
        self.__R = {
            (1, '<', 1): 0, (1, '>', 2): 0,
            (2, '<', 1): -1, (2, '>', 3): 0,
            (3, '<', 2): 0, (3, '>', 4): 0,
            (4, '<', 3): 0, (4, '>', 5): 0,
            (5, '<', 4): 0, (5, '>', 6): 0,
            (6, '<', 5): 0, (6, '>', 7): 1,
            (7, '<', 6): 0, (7, '>', 7): 0 
            }
        self.__transicoes = {(s, a): sn
                             for (s, a, sn) in self.__T
                             if s not in [1, 7]}
        
    def S(self):
        """
        @return Lista de estados (posições de 1 a 7).
        """
        return self.__S
    
    def A(self, s):
        """
        @param s: Estado atual.
        @return Lista de ações aplicáveis, vazia nos estados terminais.
        """
        return self.__A if s not in [1, 7] else []
    
    def T(self, s, a, sn):
        """
        @return Probabilidade de a ação 'a' conduzir do estado 's' ao estado 'sn'.
        """
        return self.__T[(s, a, sn)]
    
    def R(self, s, a, sn):
        """
        @return Recompensa da transição do estado 's' para o estado 'sn' com a ação 'a'.
        """
        return self.__R[(s, a, sn)]
    
    def suc(self, s, a): 
        """
        @return Lista com o estado sucessor, vazia se a ação não for aplicável.
        """
        sn = self.__transicoes.get((s, a))
        return [sn] if sn else []
    
if __name__ == "__main__":
    modelo = ModeloAmbiente7x1()
    gama = 0.5
    delta_max = 0.1
    pdm = PDM(modelo, gama, delta_max)
    U, pol = pdm.resolver()
    print(f"Utilidade: {U}")
    print(f"Política: {pol}")
