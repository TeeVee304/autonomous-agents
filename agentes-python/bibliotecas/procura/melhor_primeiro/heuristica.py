from abc import ABC, abstractmethod

class Heuristica(ABC):
    """
    Interface para definição de heurísticas.

    Uma função heurística 'h(n)' representa uma estimativa do custo do percurso desde o nó 'n' até ao nó de objectivo,
    podendo não corresponder ao valor real. Reflecte conhecimento acerca do domínio do problema, orientando o mecanismo 
    de procura (@see ProcuraInformada). 

    @author: Bruno Pereira
    """
    @abstractmethod
    def h(self, estado):
        """
        Calcula o valor heurístico para um determinado estado.

        @param estado: Estado para o qual se deseja calcular a heurística.
        @return Estimativa do custo para alcançar o estado objetivo a partir do estado fornecido (double).
        """
        raise NotImplementedError
