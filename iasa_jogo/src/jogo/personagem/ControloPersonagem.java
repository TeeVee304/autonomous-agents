package jogo.personagem;

import agente.Accao;
import agente.Controlo;
import agente.Percepcao;
import ambiente.Evento;
import jogo.ambiente.ComandoJogo;
import jogo.ambiente.EventoJogo;
import maqest.Estado;
import maqest.MaquinaEstados;

/**
 * Interface que representa o "cérebro" do personagem.
 * Irá determinar o curso de ações tomado pelo personagem com base no que perceciona.
 */
public class ControloPersonagem implements Controlo {
    private MaquinaEstados maqEst;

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

    public Estado getEstado() {
        return maqEst.getEstado();
    }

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
