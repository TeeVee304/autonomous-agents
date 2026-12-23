package agente;

/**
 * Interface que representa o "cérebro" do agente.
 * Irá determinar o curso de ações tomado pelo agente com base no que perceciona.
 */
public interface Controlo {

    public Accao processar(Percepcao percepcao);
}
