"""
Teste do cálculo de utilidade com um modelo não determinístico.

    python -m testes.teste_pdm

As verificações são feitas com 'assert'. Se uma condição for falsa, a execução termina com AssertionError.

@author: Bruno Pereira
"""
from bibliotecas.decisao_markov.modelo_pdm import ModeloPDM
from bibliotecas.decisao_markov.pdm import PDM

class ModeloTeste(ModeloPDM):
    """
    Modelo com um estado inicial e um estado final.

    A única ação conduz ao estado final com probabilidade 0.5 e recompensa 100. Caso contrário, mantém o estado inicial.

    @author: Bruno Pereira
    """
    def S(self):
        return ["inicial", "final"]

    def A(self, s):
        return ["avancar"] if s == "inicial" else []

    def T(self, s, a, sn):
        return 0.5

    def R(self, s, a, sn):
        return 100 if sn == "final" else 0

    def suc(self, s, a):
        return ["inicial", "final"]

def teste_utilidade():
    """
    Compara a utilidade calculada com a solução exata da equação de Bellman.

    De U = 0.5 * 100 + 0.5 * gama * U resulta U = 50 / (1 - 0.5 * gama).
    """
    gama = 0.9
    utilidade, politica = PDM(ModeloTeste(), gama, delta_max=1e-9).resolver()

    assert abs(utilidade["inicial"] - 50 / (1 - 0.5 * gama)) < 1e-6
    assert utilidade["final"] == 0
    assert politica == {"inicial": "avancar"}

if __name__ == "__main__":
    teste_utilidade()

    print("\nTeste concluído com sucesso.\n")
