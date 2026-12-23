package jogo;

import jogo.ambiente.AmbienteJogo;
import jogo.ambiente.EventoJogo;
import jogo.personagem.Personagem;

public class Jogo {
    /**
     * Ambiente de jogo.
     * Declarado 'static' pertencer à classe e não a uma instância específica.
     */
    private static AmbienteJogo ambiente;
    /**
     * Agente autónomo que irá interagir com o ambiente.
     * Declarado 'static' por ser comum a todas as instâncias do objeto (1).
     */
    private static Personagem personagem;

    /**
     * Executa o programa (jogo).
     * É usado um ciclo 'do-while' para que a condição seja verificada "a priori".
     * Isto garante que o código seja executado pelo menos uma vez, independentemente da condição inicial.
     * Declarado como 'stati'c porque é chamado diretamente pelo método main(), que também é 'static'.
     */
    private static void executar() {
        do {
            ambiente.evoluir();
            personagem.executar();
        } while (ambiente.getEvento() != EventoJogo.TERMINAR);
    }

    public static void main(String[] args) {
        ambiente = new AmbienteJogo();
        personagem = new Personagem(ambiente);
        executar();
    }
}
