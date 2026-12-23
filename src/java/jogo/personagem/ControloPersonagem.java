package jogo.personagem;

import agente.Accao;
import agente.Controlo;
import agente.Percepcao;
import ambiente.Evento;
import jogo.ambiente.ComandoJogo;
import jogo.ambiente.EventoJogo;
import maquinaestados.Estado;
import maquinaestados.MaquinaEstados;

/**
 * Classe que representa o "cérebro" do personagem.
 * Irá determinar o curso de ações tomado pelo personagem com base no que perceciona.
 *
 * @author Bruno Pereira
 */
public class ControloPersonagem implements Controlo {
    private MaquinaEstados maqEst;

    /**
     * Construtor da classe.
     * Define os estados, as ações e as transições da máquina de estados. O estado inicial é 'Procura'.
     */
    public ControloPersonagem() {
        // Definir os Estados
        Estado procura = new Estado("Procura");
        Estado inspeccao = new Estado("Inspecção");
        Estado observacao = new Estado("Observação");
        Estado registo = new Estado("Registo");

        // Definir as Ações correspondentes
        Accao procurar = new Accao(ComandoJogo.PROCURAR);
        Accao aproximar = new Accao(ComandoJogo.APROXIMAR);
        Accao observar = new Accao(ComandoJogo.OBSERVAR);
        Accao fotografar = new Accao(ComandoJogo.FOTOGRAFAR);

        // Definir as Transições
        procura
                .transicao(EventoJogo.ANIMAL, observacao, aproximar)
                .transicao(EventoJogo.RUIDO, inspeccao, aproximar)
                .transicao(EventoJogo.SILENCIO, procura, procurar);
        inspeccao
                .transicao(EventoJogo.ANIMAL, observacao, aproximar)
                .transicao(EventoJogo.RUIDO, inspeccao, procurar)
                .transicao(EventoJogo.SILENCIO, procura);
        observacao
                .transicao(EventoJogo.FUGA, inspeccao)
                .transicao(EventoJogo.ANIMAL, registo, observar);
        registo
                .transicao(EventoJogo.ANIMAL, registo, fotografar)
                .transicao(EventoJogo.FUGA, procura)
                .transicao(EventoJogo.FOTOGRAFIA, procura);

        // Criar a Máquina de Estados de acordo com as configurações definidas
        maqEst = new MaquinaEstados(procura);
    }

    /**
     * Obtém o estado atual do personagem.
     * @return Estado atual.
     */
    public Estado getEstado() {
        return maqEst.getEstado();
    }

    /**
     * Processa uma perceção na máquina de estados e apresenta, na consola, o estado resultante.
     * @param percepcao Perceção do ambiente.
     * @return Ação associada à transição. Null se não houver transição válida ou ação associada.
     */
    @Override
    public Accao processar(Percepcao percepcao) {
        Evento evento = percepcao.getEvento();
        Accao accao = maqEst.processar(evento);
        System.out.printf("Estado: %s", getEstado().getNome());
        return accao;
    }

    /**
     * Apresenta, na consola, a instância de {@link ControloPersonagem} em questão.
     */
    private void mostrar() {
        System.out.printf("\nControloPersonagem: %s\n", this);
    }
}
