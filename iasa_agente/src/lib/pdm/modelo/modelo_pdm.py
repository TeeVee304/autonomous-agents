from abc import ABC, abstractmethod

class ModeloPDM(ABC):
    """
    Classe abstrata que serve de interface para o modelo PDM (Processo de Decisão de Markov). Consultar "15-pds.pdf", slide 8.
    
    Trata-se de um modelo matemático para a tomada de decisões sequenciais em ambientes onde os resultados são 
    parcialmente aleatórios e estão sob o controlo de um decisor, no caso, o agente. 
    É caracterizado por um conjunto de estados, ações possíveis, um modelo de transição e um modelo de recompensa
    """
    @abstractmethod
    def S():
        """
        Retorna o conjunto de todos os estados possíveis no modelo PDM.
        @return List<Estado>
        """
        raise NotImplementedError

    @abstractmethod
    def A(s):
        """
        Retorna o conjunto de operadores aplicáveis a um estado (ações).
        @param s: Estado atual
        @return List<Operador>
        """
        raise NotImplementedError

    @abstractmethod
    def T(s, a, sn):
        """
        Função de transição de estado.
        @param s: Estado atual
        @param a: Operador aplicado
        @param sn: Estado sucessor
        @return Probabilidade de transição para o próximo estado (double)
        """
        raise NotImplementedError

    @abstractmethod
    def R(s, a, sn):
        """
        Função de recompensa.
        @param s: Estado atual
        @param a: Operador aplicado
        @param sn: Estado sucessor
        @return Recompensa recebida pela transição de estado (double)
        """
        raise NotImplementedError
    
    @abstractmethod
    def suc(s, a):
        """
        Retorna uma estimativa dos estados sucessores possíveis como resultado da aplicação do operador 'a' sobre o estado 's'.
        @param s: Estado atual
        @param a: Operador aplicado
        @return List<Estado>
        """
        raise NotImplementedError