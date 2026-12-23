from sae.defamb import DEF_AMB
from sae import Ambiente, Transdutor, Direccao, Elemento
from control_delib.modelo.modelo_mundo import ModeloMundo
from control_delib.modelo.estado_agente import EstadoAgente
from control_delib.controlo_delib import MecDelib
from control_delib.controlo_delib import ControloDelib
from plan.plan_pee.planeador_pee import PlaneadorPEE
# Módulos executáveis são obrigados a utilizar imports absolutos

def teste_modelo_mundo(percepcao):
    modelo_mundo = ModeloMundo()

    modelo_mundo.actualizar(percepcao)
    assert modelo_mundo.alterado == True; # TODO: Explicar assert

    estado = modelo_mundo.obter_estado()
    assert estado.posicao == (0, 0)

    estados = modelo_mundo.obter_estados()
    assert len(estados) == 671

    operadores = modelo_mundo.obter_operadores()
    assert len(operadores) == 4

    estado = EstadoAgente((28, 9))
    elemento = modelo_mundo.obter_elemento(estado)
    assert elemento == Elemento.ALVO

    return modelo_mundo

def teste_mec_delib(modelo_mundo):
    mec_delib = MecDelib(modelo_mundo)
    
    objectivos = mec_delib.deliberar()
    assert len(objectivos) == 3

    return mec_delib, objectivos

def teste_planeador_pee(modelo_mundo, objectivos):
    planeador = PlaneadorPEE()

    plano = planeador.planear(modelo_mundo, objectivos)
    assert plano.dimensao == 37

    return planeador

def teste_controlo_delib(planeador, percepcao):
    controlo = ControloDelib(planeador)

    accao = controlo.processar(percepcao)
    assert accao.direccao == Direccao.SUL

# Ativação do teste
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

    print("\nTeste concluido com sucesso.\n")