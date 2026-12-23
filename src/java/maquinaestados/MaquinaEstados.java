package maquinaestados;

import agente.Accao;
import ambiente.Evento;

/**
 * Classe que representa uma máquina de estados.
 *
 * @author Bruno Pereira
 */
public class MaquinaEstados {
    private Estado estado;

    /**
     * Construtor da máquina de estados.
     * @param estadoInicial O estado inicial da máquina de estados.
     */
    public MaquinaEstados(Estado estadoInicial) {
        estado = estadoInicial;
    }

    /**
     * Retorna o estado atual da máquina de estados.
     * @return O estado atual.
     */
    public Estado getEstado() {
        return estado;
    }

    /**
     * Em resposta a um evento, realiza uma transição de estado caso haja transição correspondente.
     * A variável local 'accao' evita múltiplas saídas do método.
     * @param evento O evento a ser processado.
     * @return A ação resultante da transição. Null se não houver transição válida ou ação associada.
     */
    public Accao processar(Evento evento) {
        Accao accao = null;
        Transicao transicao = estado.processar(evento);
        if (transicao != null) {
            estado = transicao.getEstadoSucessor();
            accao = transicao.getAccao();
        } return accao;
    }
}
