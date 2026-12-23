package jogo.ambiente;

import ambiente.Evento;

/**
 * Eventos que podem ocorrer no ambiente de jogo.
 */
public enum EventoJogo implements Evento {
    SILENCIO,
    RUIDO,
    ANIMAL,
    FUGA,
    FOTOGRAFIA,
    TERMINAR;

    @Override
    public void mostrar() {
        System.out.printf("\nEvento: %s\n", this);
    }
}
