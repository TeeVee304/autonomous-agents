from modelo.modelo_pdm import ModeloPDM
from pdm import PDM

class ModeloAmbiente7x1(ModeloPDM):
    """
    TODO: Documentar
    """
    def __init__(self):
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
        return self.__S
    
    def A(self, s):
        return self.__A if s not in [1, 7] else []
    
    def T(self, s, a, sn):
        return self.__T[(s, a, sn)]
    
    def R(self, s, a, sn):
        return self.__R[(s, a, sn)]
    
    def suc(self, s, a): 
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