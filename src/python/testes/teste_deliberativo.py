"""
Teste do agente deliberativo no ambiente 4 e num ambiente com um alvo inalcançável.

    python -m testes.teste_deliberativo

As verificações são feitas com 'assert'. Se uma condição for falsa, a execução termina com AssertionError.

@author: Bruno Pereira
"""
from sae import Direccao, Elemento
from sae.defamb import DEF_AMB
from sae.ambiente.ambiente import Ambiente
from sae.agente.transdutor import Transdutor
from agentes.deliberativo.modelo_mundo.modelo_mundo import ModeloMundo
from agentes.deliberativo.modelo_mundo.estado_agente import EstadoAgente
from agentes.deliberativo.mecanismo_deliberativo import MecDelib
from agentes.deliberativo.controlo_deliberativo import ControloDelib
from bibliotecas.planeamento.procura.planeador_pee import PlaneadorPEE

def teste_modelo_mundo(percepcao):
    """
    Verifica o modelo do mundo após a primeira perceção.
    @param percepcao: Perceção inicial do ambiente.
    @return ModeloMundo: Modelo do mundo atualizado.
    """
    modelo_mundo = ModeloMundo()

    modelo_mundo.actualizar(percepcao)
    assert modelo_mundo.alterado # O modelo começa vazio, por isso a primeira perceção altera-o sempre

    estado = modelo_mundo.obter_estado()
    assert estado.posicao == (0, 0)

    estados = modelo_mundo.obter_estados()
    assert len(estados) == 671 # Posições sem obstáculo

    operadores = modelo_mundo.obter_operadores()
    assert len(operadores) == 4 # Um por direção

    estado = EstadoAgente((28, 9))
    elemento = modelo_mundo.obter_elemento(estado)
    assert elemento == Elemento.ALVO

    return modelo_mundo

def teste_mec_delib(modelo_mundo):
    """
    Verifica se é gerado um objetivo por cada alvo.
    @param modelo_mundo: Modelo do mundo atualizado.
    @return Tuplo (mecanismo de deliberação, objetivos).
    """
    mec_delib = MecDelib(modelo_mundo)
    
    objectivos = mec_delib.deliberar()
    assert len(objectivos) == 3

    return mec_delib, objectivos

def teste_planeador_pee(modelo_mundo, objectivos):
    """
    Verifica a dimensão dos planos para o alvo mais próximo e para o mais distante.
    @param modelo_mundo: Modelo do mundo atualizado.
    @param objectivos: Objetivos gerados pelo mecanismo de deliberação.
    @return PlaneadorPEE: Planeador que seleciona o alvo mais próximo.
    """
    planeador = PlaneadorPEE()

    plano = planeador.planear(modelo_mundo, objectivos)
    assert plano.dimensao == 37

    plano = PlaneadorPEE(mais_distante=True).planear(modelo_mundo, objectivos)
    assert plano.dimensao == 66

    return planeador

def teste_controlo_delib(planeador, percepcao):
    """
    Verifica a primeira ação gerada pelo ciclo de decisão completo.
    @param planeador: Planeador a utilizar pelo controlo.
    @param percepcao: Perceção inicial do ambiente.
    """
    controlo = ControloDelib(planeador)

    accao = controlo.processar(percepcao)
    assert accao.direccao == Direccao.SUL

def teste_alvo_inalcancavel():
    """
    Verifica se o planeador passa ao alvo seguinte quando o preferido está cercado por obstáculos.
    """
    ambiente = Ambiente(["@.OOO.A",
                         "..OAO..",
                         "..OOO..",
                         "......."])
    transdutor = Transdutor()
    transdutor.iniciar(ambiente)
    modelo_mundo = ModeloMundo()
    modelo_mundo.actualizar(transdutor.percepcionar())

    objectivos = MecDelib(modelo_mundo).deliberar()
    assert [objectivo.posicao for objectivo in objectivos] == [(3, 1), (6, 0)] # O mais próximo está cercado

    plano = PlaneadorPEE().planear(modelo_mundo, objectivos)
    assert plano.dimensao == 12 # Percurso até (6, 0), a contornar os obstáculos

    assert PlaneadorPEE().planear(modelo_mundo, objectivos[:1]) is None # Nenhum alvo alcançável

if __name__ == "__main__":
    num_amb = 4
    ambiente = Ambiente(DEF_AMB[num_amb])
    transdutor = Transdutor()
    transdutor.iniciar(ambiente)
    percepcao = transdutor.percepcionar()

    # Teste do modelo do mundo
    modelo_mundo = teste_modelo_mundo(percepcao)

    # Teste do mecanismo deliberativo
    mec_delib, objectivos = teste_mec_delib(modelo_mundo)

    # Teste do planeador
    planeador = teste_planeador_pee(modelo_mundo, objectivos)

    # Teste do controlo deliberativo
    teste_controlo_delib(planeador, percepcao)

    # Teste com um alvo inalcançável
    teste_alvo_inalcancavel()

    print("\nTeste concluído com sucesso.\n")
