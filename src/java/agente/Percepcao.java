package agente;

import ambiente.Evento;

/**
 * Classe que representa a parte sensorial do agente.
 * Captura um evento ocorrido no ambiente.
 *
 * @author Bruno Pereira
 */
public class Percepcao {
    private Evento evento;

    /**
     * Construtor da classe.
     * @param evento Evento percecionado.
     */
    public Percepcao(Evento evento) {
        this.evento = evento;
    }

    /**
     * Obtém o evento percecionado.
     *
     * @return Evento percecionado.
     */
    public Evento getEvento() {
        return evento;
    }
}