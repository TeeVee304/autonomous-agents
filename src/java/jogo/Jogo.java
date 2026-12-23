package jogo;

import jogo.ambiente.AmbienteJogo;
import jogo.ambiente.EventoJogo;
import jogo.personagem.Personagem;

/**
 * Jogo de consola em que um personagem autónomo reage aos eventos indicados pelo utilizador.
 * <p>
 * Os códigos dos eventos são s (silêncio), r (ruído), a (animal), f (fuga), o (fotografia) e t (terminar).
 * Um código desconhecido não provoca qualquer transição.
 * </p>
 *
 * @author Bruno Pereira
 */
public class Jogo {
    /**
     * Ambiente de jogo.
     * Declarado 'static' por pertencer à classe e não a uma instância específica.
     */
    private static AmbienteJogo ambiente;
    /**
     * Agente autónomo que irá interagir com o ambiente.
     * Declarado 'static' pelo mesmo motivo.
     */
    private static Personagem personagem;

    /**
     * Executa o programa (jogo).
     * É usado um ciclo 'do-while' para que a condição seja verificada a posteriori.
     * Isto garante que o código seja executado pelo menos uma vez, independentemente da condição inicial.
     * Declarado 'static' porque é chamado diretamente pelo método main(), que também é 'static'.
     */
    private static void executar() {
        do {
            ambiente.evoluir();
            personagem.executar();
        } while (ambiente.getEvento() != EventoJogo.TERMINAR);
    }

    /**
     * Ponto de entrada do programa. Cria o ambiente e o personagem, e inicia o jogo.
     * @param args Argumentos da linha de comandos (não utilizados).
     */
    public static void main(String[] args) {
        ambiente = new AmbienteJogo();
        personagem = new Personagem(ambiente);
        executar();
    }
}
