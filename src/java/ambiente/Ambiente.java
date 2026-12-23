package ambiente;

/**
 * Interface que representa o ambiente a que o agente pertence.
 * O agente é capaz de percecionar e agir sobre o ambiente.
 *
 * @author Bruno Pereira
 */
public interface Ambiente {
    /**
     * Faz o ambiente evoluir para o instante seguinte.
     */
    public void evoluir();

    /**
     * Dá ao agente a conhecer um evento ocorrido.
     * @return Evento ocorrido no ambiente, que será percecionado pelo agente.
     */
    public Evento observar();

    /**
     * Aplica a ação do agente.
     * @param comando Ação exercida pelo agente sobre o ambiente.
     */
    public void executar(Comando comando);
}
