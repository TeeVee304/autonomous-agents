package maqest;

import agente.Accao;

/**
 * Classe que representa uma transição entre dois estados de uma máquina de estados.
 * <p>
 * Uma transição é definida por um estado sucessor e, opcionalmente, uma ação a ser
 * executada quando a transição ocorre.
 * </p>
 */
public class Transicao {
    private Estado estadoSucessor;
    private Accao accao;

    public Transicao(Estado estadoSucessor, Accao accao) {
        this.estadoSucessor = estadoSucessor;
        this.accao = accao;
    }

    /**
     * Retorna o estado sucessor da transição.
     * @return O estado sucessor.
     */
    public Estado getEstadoSucessor() {
        return estadoSucessor;
    }

    /**
     * Retorna a ação que será executada durante a transição.
     * @return A ação a ser executada.
     */
    public Accao getAccao() {
        return accao;
    }
}
