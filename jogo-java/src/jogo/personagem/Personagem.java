package jogo.personagem;

import agente.Agente;
import jogo.ambiente.AmbienteJogo;

/**
 * Classe que representa o agente autónomo no contexto específico do jogo.
 *
 * @author Bruno Pereira
 */
public class Personagem extends Agente {

    /**
     * Construtor da classe.
     * Invoca o construtor da superclasse {@link Agente} para inicializar os seus atributos,
     * também herdados.
     *
     * @param ambiente Ambiente com que o agente interage.
     */
    public Personagem(AmbienteJogo ambiente) {
        super(ambiente, new ControloPersonagem());
    }
}
