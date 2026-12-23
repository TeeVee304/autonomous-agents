package agente;

import ambiente.Ambiente;
import ambiente.Evento;

/**
 * Classe que representa um agente autónomo que interage com o ambiente.
 *
 * @author Bruno Pereira
 */
public abstract class Agente {
    private Ambiente ambiente;
    private Controlo controlo;

    /**
     * Construtor da classe.
     *
     * @param ambiente Ambiente com que o agente interage.
     * @param controlo Central de controlo que pertence ao agente.
     */
    public Agente(Ambiente ambiente, Controlo controlo) {
        this.ambiente = ambiente;
        this.controlo = controlo;
    }

    /**
     * Executa um ciclo do agente, que perceciona o ambiente, processa a perceção e atua.
     */
    public void executar() {
        Percepcao percepcao = percepcionar();
        Accao accao = controlo.processar(percepcao);
        actuar(accao);
    };

    /**
     * Perceciona um evento ocorrido no ambiente.
     * @return Perceção do evento detetado.
     */
    protected Percepcao percepcionar() {
        Evento evento = ambiente.observar();
        return new Percepcao(evento);
    }

    /**
     * O agente atua sobre o ambiente.
     * @param accao Ação a ser executada. Null se não houver ação a executar.
     */
    protected void actuar(Accao accao) {
        if (accao != null)
            ambiente.executar(accao.getComando());
    }
}
