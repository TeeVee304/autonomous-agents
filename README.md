# Autonomous Agents

Autonomous agents in Java and Python, based on a finite-state machine, reactive behaviours, A\* planning and Markov decision processes (MDP).

Coursework for *Inteligência Artificial para Sistemas Autónomos* (IASA), Licenciatura em Engenharia Informática e Multimédia, ISEL, 2024/25. Code and comments are in Portuguese.

| Environment 4 | `pee`: plan to the nearest target | `pdm`: utility and policy |
|---|---|---|
| <img src="docs/ambiente.svg" width="240" alt="Grid with obstacles, three targets and the agent"> | <img src="docs/plano-pee.svg" width="240" alt="Internal model with the path planned to one target"> | <img src="docs/politica-pdm.svg" width="240" alt="Internal model with the utility and the chosen direction in each cell"> |

Simulator state after 14 steps. Obstacles are grey and targets are green. In the `pdm` view, brighter green means higher utility and targets are outlined in yellow.

## Agents

| Agent | Architecture | Decision |
|---|---|---|
| Game character (Java) | Reactive, with internal state | Finite-state machine: events trigger transitions and actions |
| `reactivo` | Reactive | Fixed hierarchy of behaviours: approach target, avoid obstacle, explore with memory, explore at random |
| `pee` | Deliberative | A\* search over a world model, one target at a time |
| `pdm` | Deliberative | Value iteration over a world model; one policy covers all targets |

The Java character reacts to events typed on the console. The Python agents collect targets in the grid environments of the SAE simulator.

## Results

Steps needed to collect all targets, measured without the graphical interface:

| Environment | Size | Targets | `reactivo` | `pee`, nearest first | `pee`, farthest first | `pdm` |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 20×20 | 31 | 356 | 166 | 607 | 164 |
| 2 | 10×10 | 1 | 1422 | 23 | 23 | 23 |
| 3 | 15×15 | 2 | 260 | 58 | 43 | 43 |
| 4 | 30×30 | 3 | >5000 | 187 | 231 | 187 |
| 5 | 20×20 | 1 | 3439 | 33 | 33 | 33 |
| 6 | 40×39 | 1 | >5000 | 61 | 61 | 61 |
| 7 | 40×39 | 1 | 161 | 18 | 18 | 18 |

`reactivo` explores at random: the value is the median of 10 runs, each limited to 5000 steps. The other agents are deterministic.

## Running

### Python agents

Requires Python 3.11 or later with Tkinter. No other packages are needed.

```sh
cd agentes-python
python executar.py
python executar.py --agente pdm --ambiente 6
python executar.py --agente pee --ambiente 1 --alvo distante
python executar.py --agente reactivo --ambiente 1
```

| Option | Values | Default |
|---|---|---|
| `--agente` | `reactivo`, `pee`, `pdm` | `pee` |
| `--ambiente` | `1` to `7` | `4` |
| `--alvo` (`pee` only) | `proximo` (nearest first), `distante` (farthest first) | `proximo` |

Keys, with the main window focused: `p` pause, `e` single step, `v` maximum speed, `i` restart, `t` quit.

Examples and tests do not open the simulator:

```sh
python -m exemplos.contagem
python -m exemplos.ambiente_7x1
python -m testes.teste_procura
python -m testes.teste_deliberativo
```

### Java game

Requires JDK 9 or later.

```sh
cd jogo-java
javac -encoding UTF-8 --release 8 -d out -sourcepath src src/jogo/Jogo.java
java -cp out jogo.Jogo
```

Events: `s` silence, `r` noise, `a` animal, `f` escape, `o` photograph, `t` quit.

## Structure

```
.
├── agentes-python
│   ├── executar.py               entry point
│   ├── agentes
│   │   ├── reactivo              agent, control and behaviours
│   │   └── deliberativo          agents, control, deliberation and world model
│   ├── bibliotecas               generic libraries, independent of agents and simulator
│   │   ├── esquemas_reactivos    stimuli, responses and behaviour selection
│   │   ├── modelo_problema       state, operator and problem
│   │   ├── procura               state-space search: breadth-, depth- and best-first
│   │   ├── decisao_markov        MDP: model, utility and policy
│   │   └── planeamento           planners based on search and on MDP
│   ├── exemplos                  library examples
│   ├── testes                    executable tests
│   └── sae                       simulator (third party)
├── jogo-java/src
│   ├── agente, ambiente          generic agent and environment
│   ├── maquinaestados            generic finite-state machine
│   └── jogo                      game environment, character and entry point
└── docs                          images
```

Dependencies between the Python packages, without examples and tests:

```mermaid
flowchart TD
    executar[executar.py] --> sae & reactivo & deliberativo
    reactivo --> sae & esquemas_reactivos
    deliberativo --> sae & planeamento & modelo_problema
    planeamento --> procura & decisao_markov & modelo_problema
    procura --> modelo_problema
    subgraph agentes
        reactivo
        deliberativo
    end
    subgraph bibliotecas
        esquemas_reactivos
        planeamento
        procura
        decisao_markov
        modelo_problema
    end
```

## Limitations

- `pdm`: the utility function does not weight the discounted term by the transition probability. The result matches the Bellman equation only for deterministic models, such as those included here.
- `pee`: if the selected target is unreachable, the agent stops, even if other targets are reachable.
- `pee`, `pdm`: planning blocks the simulator window, for about 4 seconds with `pdm` in environments 6 and 7.
- `reactivo`: collection of all targets is not guaranteed.

## Credits

The [SAE 2.0](agentes-python/sae) simulator is by Luís Morgado (ISEL). It is included unmodified, with its author credited by an `@author` tag in every file. All rights remain with the author.

The remaining code is by Bruno Pereira. The architecture follows the IASA course material.
