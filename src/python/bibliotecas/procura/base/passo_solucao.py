from dataclasses import dataclass
from bibliotecas.modelo_problema.operador import Operador
from bibliotecas.modelo_problema.estado import Estado

@dataclass
class PassoSolucao:
    """
    Dataclass que descreve um passo de uma solução.
    Dataclasses são uma funcionalidade do Python que facilita a criação de classes que servem o propósito único de armazenar dados.

    @author: Bruno Pereira
    """
    estado: Estado
    operador: Operador