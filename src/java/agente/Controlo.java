package agente;

/**
 * Interface que representa o "cérebro" do agente.
 * Irá determinar o curso de ações tomado pelo agente com base no que perceciona.
 *
 * @author Bruno Pereira
 */
public interface Controlo {

    /**
     * Processa uma perceção.
     * @param percepcao Perceção do ambiente.
     * @return Ação a executar. Null se não houver ação a executar.
     */
    public Accao processar(Percepcao percepcao);
}
