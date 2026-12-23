package maquinaestados;

import agente.Accao;

/**
 * Classe que representa uma transição entre dois estados de uma máquina de estados.
 * <p>
 * Uma transição é definida por um estado sucessor e, opcionalmente, uma ação a ser
 * executada quando a transição ocorre.
 * </p>
 *
 * @author Bruno Pereira
 */
public class Transicao {
    private Estado estadoSucessor;
    private Accao accao;

    /**
     * Construtor da classe.
     * @param estadoSucessor Estado para o qual ocorre a transição.
     * @param accao Ação a ser executada durante a transição. Null se não houver ação associada.
     */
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
     * @return A ação a ser executada. Null se não houver ação associada.
     */
    public Accao getAccao() {
        return accao;
    }
}
