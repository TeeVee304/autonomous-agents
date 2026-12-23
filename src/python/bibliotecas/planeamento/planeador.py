from abc import ABC, abstractmethod

class Planeador(ABC):
    """
    Interface. Encapsula o processo de raciocínio que define o curso de ações a seguir por um agente.

    @author: Bruno Pereira
    """
    @abstractmethod
    def planear(self, modelo_plan, objectivos):
        """
        Gera um plano de ações com base num modelo do mundo e objetivos.

        @param modelo_plan: O modelo de planeamento que descreve o ambiente (estados, operadores) @see ModeloPlan.
        @param objectivos: Uma lista de estados que representam os objetivos a serem alcançados.
        @return Plano: Plano que define as ações a serem tomadas para atingir os objetivos.
        """
        raise NotImplementedError
