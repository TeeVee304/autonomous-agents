package agente;

import ambiente.Ambiente;
import ambiente.Evento;

/**
 * Classe que representa um agente autónomo que interage com o ambiente.
 */
public abstract class Agente {
    private Ambiente ambiente;
    private Controlo controlo;

    /**
     * Contrutor da classe.
     *
     * @param ambiente Ambiente com que o agente interage.
     * @param controlo Central de controlo que pertence ao agente.
     */
    public Agente(Ambiente ambiente, Controlo controlo) {
        this.ambiente = ambiente;
        this.controlo = controlo;
    }

    /**
     * Executa o comportamente pretendido do agente,
     */
    public void executar() {
        Percepcao percepcao = percepcionar();
        Accao accao = controlo.processar(percepcao);
        actuar(accao);
    };

    /**
     * Perceciona um evento ocorrido no ambiente.
     * @return Evento detetado.
     */
    protected Percepcao percepcionar() {
        Evento evento = ambiente.observar();
        return new Percepcao(evento);
    }

    /**
     * O agente atua sobre o ambiente.
     * @param accao Ação a ser executada.
     */
    protected void actuar(Accao accao) {
        if (accao != null)
            ambiente.executar(accao.getComando());
    }
}
