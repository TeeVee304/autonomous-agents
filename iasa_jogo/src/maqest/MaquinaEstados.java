package maqest;

import agente.Accao;
import ambiente.Evento;

/**
 * Classe que representa uma máquina de estados.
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
     * @param evento O evento a ser processado.
     * @return A ação resultante da transição ou 'null' se não houver transição válida.
     * <p>
     * @fix Na versão original do método, a varíavel local 'accao' não existia.
     * Como tal, o bloco de código 'if' tinha um 'else' correspondente que retornava null.
     * Esta implementação foi revertida para evitar múltiplas saídas do método.
     * </p>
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
