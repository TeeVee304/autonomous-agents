package maquinaestados;

import agente.Accao;
import ambiente.Evento;

import java.util.HashMap;
import java.util.Map;

/**
 * Classe que representa um estado constituinte de uma máquina de estados.
 *
 * @author Bruno Pereira
 */
public class Estado {
    private String nome;

    /**
     * Mapa que associa eventos a transições possíveis a partir deste estado.
     * <p>
     * No contexto de um jogo, cada evento que o personagem perceciona pode levar a uma
     * transição para um novo estado, executando (ou não) uma ação correspondente. Este mapa
     * define essas associações.
     * </p>
     */
    private Map<Evento, Transicao> transicoes;

    /**
     * Construtor da classe Estado.
     * @param nome Nome do estado.
     */
    public Estado(String nome) {
        this.nome = nome;
        transicoes = new HashMap<Evento, Transicao>();
    }

    /**
     * Retorna o nome do estado.
     * @return Nome do estado.
     */
    public String getNome() {
        return nome;
    }

    /**
     * Processa um evento e retorna a transição correspondente.
     *
     * @param evento Evento a ser processado.
     * @return Transição correspondente. Null se não houver transição válida.
     */
    public Transicao processar(Evento evento) {
        return transicoes.get(evento);
    }

    /**
     * Cria e adiciona uma transição entre estados sem ação associada.
     *
     * @param evento Evento que dispara a transição.
     * @param estadoSucessor Estado para o qual ocorre a transição.
     * @return Este estado, para permitir o encadeamento de chamadas.
     */
    public Estado transicao(Evento evento, Estado estadoSucessor) {
        transicoes.put(evento, new Transicao(estadoSucessor, null));
        return this;
    }

    /**
     * Cria e adiciona uma transição entre estados com uma ação associada.
     *
     * @param evento Evento que dispara a transição.
     * @param estadoSucessor Estado para o qual ocorre a transição.
     * @param accao Ação a ser executada durante a transição.
     * @return Este estado, para permitir o encadeamento de chamadas.
     */
    public Estado transicao(Evento evento, Estado estadoSucessor, Accao accao) {
        transicoes.put(evento, new Transicao(estadoSucessor, accao));
        return this;
    }
}
