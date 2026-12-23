package jogo.ambiente;

import ambiente.Ambiente;
import ambiente.Comando;
import ambiente.Evento;

import java.util.HashMap;
import java.util.Scanner;

/**
 * Representa um ambiente de jogo.
 *
 * @author Bruno Pereira
 */
public class AmbienteJogo implements Ambiente {
    /**
     * Último {@link Evento} ocorrido/gerado.
     */
    private EventoJogo evento  = null;
    /**
     * Tabela de eventos que podem ocorrer no ambiente de jogo e os 'comandos' de utilizador associados.
     */
    private HashMap<String, EventoJogo> eventos = new HashMap<>();
    /**
     * Objeto que permite a entrada de dados do utilizador via teclado.
     */
    private final Scanner scanner = new Scanner(System.in);

    /**
     * Construtor da classe.
     * {@link HashMap} utilizado em alternativa ao 'switch-case'
     * para melhor responder ao input do utilizador.
     */
    public AmbienteJogo() {
        eventos.put("s", EventoJogo.SILENCIO);
        eventos.put("r", EventoJogo.RUIDO);
        eventos.put("a", EventoJogo.ANIMAL);
        eventos.put("f", EventoJogo.FUGA);
        eventos.put("o", EventoJogo.FOTOGRAFIA);
        eventos.put("t", EventoJogo.TERMINAR);
    }

    /**
     * Atualiza o atributo 'evento'.
     */
    @Override
    public void evoluir() {
        evento = gerarEvento();
    }

    /**
     * Se o evento já tiver sido gerado, é apresentado ao utilizador.
     * @return Atributo 'evento'.
     */
    @Override
    public Evento observar() {
        if (evento != null)
            evento.mostrar();
        return evento;
    }

    /**
     * Apresenta, na consola, o comando executado pelo agente.
     * @param comando Comando executado.
     */
    @Override
    public void executar(Comando comando) {
        comando.mostrar();
    }

    /**
     * De acordo com o input do utilizador via teclado, gera um evento, consultando a tabela de eventos.
     * @return Evento associado ao código introduzido. Null se o código for desconhecido.
     */
    private EventoJogo gerarEvento() {
        System.out.print("\nEvento? ");
        String codigoEvento = scanner.next();
        return eventos.get(codigoEvento);
    }

    /**
     * Devolve o atributo 'evento'. Read-only.
     * @return Atributo 'evento'.
     */
    public Evento getEvento() {
        return evento;
    }
}
