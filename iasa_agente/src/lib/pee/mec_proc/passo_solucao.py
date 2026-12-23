from dataclasses import dataclass
from mod.operador import Operador
from mod.estado import Estado

@dataclass
class PassoSolucao:
    """
    Dataclass que descreve um passo de uma solução.
    Dataclasses são uma funcionalidade do Python que facilita a criação de classes que servem o propósito único de armazenar dados.
    """
    estado: Estado
    operador: Operador