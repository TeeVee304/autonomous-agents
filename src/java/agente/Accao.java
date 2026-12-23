package agente;

import ambiente.Comando;

/**
 * Classe que representa uma ação exercida pelo agente sobre o ambiente.
 *
 * @author Bruno Pereira
 */
public class Accao {

    private Comando comando;

    /**
     * Construtor da classe.
     *
     * @param comando O comando a ser executado durante a ação [read-only].
     */
    public Accao(Comando comando) {
        this.comando = comando;
    }

    /**
     * Obtém o comando associado à ação.
     *
     * @return O comando da ação.
     */
    public Comando getComando() {
        return comando;
    }
}