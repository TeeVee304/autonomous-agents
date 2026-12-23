package jogo.ambiente;

import ambiente.Comando;

/**
 * Comandos que o personagem pode executar no ambiente de jogo.
 *
 * @author Bruno Pereira
 */
public enum ComandoJogo implements Comando {
    PROCURAR,
    APROXIMAR,
    OBSERVAR,
    FOTOGRAFAR;

    @Override
    public void mostrar() {
        System.out.printf("\nComando: %s\n", this);
    }
}
