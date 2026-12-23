# Autonomous Agents

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-9+-437291?logo=openjdk&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-154f5b)

Collecting targets in a 2D grid with obstacles, approached three ways: with reactive behaviours, with A\* planning, and with a policy computed as a Markov decision process (MDP). A separate Java console game has a character driven by a finite-state machine.

The search, planning and MDP libraries are written from scratch in Python and do not depend on the agents or the simulator. The three Python agents are compared on seven environments by the number of steps they need to collect every target.

> Academic project - Artificial Intelligence for Autonomous Systems (*Inteligência Artificial para Sistemas Autónomos*), BSc in Computer Science and Multimedia Engineering (LEIM), ISEL. Code and comments are in Portuguese.

| Environment 4 | `pee`: plan to the nearest target | `pdm`: utility and policy |
| :-: | :-: | :-: |
| <img src="docs/ambiente.svg" width="240" alt="Grid with obstacles, three targets and the agent"> | <img src="docs/plano-pee.svg" width="240" alt="Internal model with the path planned to one target"> | <img src="docs/politica-pdm.svg" width="240" alt="Internal model with the utility and the chosen direction in each cell"> |

Simulator state after $14$ steps. Obstacles are grey and targets are green. In the `pdm` view, brighter green means higher utility and targets are outlined in yellow.

---

## Agents

| Agent | Architecture | Decision |
| :-- | :-- | :-- |
| `reactivo` | Reactive | Fixed hierarchy of behaviours: approach target, avoid obstacle, explore with memory, explore at random |
| `pee` | Deliberative | A\* search over a world model, one target at a time |
| `pdm` | Deliberative | Value iteration over a world model, with one policy for all targets |
| Game character (Java) | Reactive, with internal state | Finite-state machine, where events typed on the console trigger transitions and actions |

The names follow the Portuguese terms: *procura em espaço de estados* (state-space search) and *processo de decisão de Markov*.

The main parameters, all set in the code:

| Agent | Parameter | Value | Effect |
| :-- | :-- | :-: | :-- |
| `reactivo` | Stimulus decay | $0.9$ | Closer targets produce a stronger stimulus |
| `reactivo` | Memory size | $100$ | Avoids repeating recent positions and directions |
| `reactivo` | Rotation probability | $0.7$ | Chance of turning instead of advancing when exploring at random |
| `pee` | Heuristic | Euclidean distance | Never overestimates the path, so A\* returns a shortest one |
| `pdm` | Discount factor | $0.95$ | Utility falls with the number of steps to a target |
| `pdm` | Target reward | $1000$ | Only transitions into a target are rewarded |
| `pdm` | Convergence threshold | $1.0$ | Value iteration stops when no utility changes by more than this |

## Results

Steps to collect all targets. Bold marks the best result where the planning agents differ:

| Environment | Size | Targets | `reactivo` | `pee`, nearest first | `pee`, farthest first | `pdm` |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | $20 \times 20$ | $31$ | $356$ | $166$ | $607$ | **164** |
| 2 | $10 \times 10$ | $1$ | $1422$ | $23$ | $23$ | $23$ |
| 3 | $15 \times 15$ | $2$ | $260$ | $58$ | **43** | **43** |
| 4 | $30 \times 30$ | $3$ | $> 5000$ | **187** | $231$ | **187** |
| 5 | $20 \times 20$ | $1$ | $3439$ | $33$ | $33$ | $33$ |
| 6 | $40 \times 39$ | $1$ | $> 5000$ | $61$ | $61$ | $61$ |
| 7 | $40 \times 39$ | $1$ | $161$ | $18$ | $18$ | $18$ |

The planning agents are deterministic. `reactivo` explores at random, so its value is the median of $10$ runs, each limited to $5000$ steps.

`pdm` has the lowest count, alone or tied, in every environment. With a single target it ties with `pee`, since both follow a shortest path. The order of collection makes the difference when there are several.

`pee` ranks targets by straight-line distance, which ignores obstacles. In environment 3 the target nearest in a straight line is $29$ steps away and the other only $14$, so nearest first loses. The utility used by `pdm` falls with the length of the actual path, and it collects the closer one first.

`reactivo` has no world model and only heads for targets it can see. It finished all $10$ runs in environments 1, 2, 3 and 7, but only $7$ in environment 5, $2$ in environment 6 and none in environment 4.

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
| :-- | :-- | :-: |
| `--agente` | `reactivo`, `pee`, `pdm` | `pee` |
| `--ambiente` | `1` to `7` | `4` |
| `--alvo` (`pee` only) | `proximo` (nearest first), `distante` (farthest first) | `proximo` |

With the main window focused, the simulator responds to these keys:

| `p` | `e` | `v` | `i` | `t` |
| :-: | :-: | :-: | :-: | :-: |
| Pause | Single step | Maximum speed | Restart | Quit |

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

Each event is typed as a letter:

| `s` | `r` | `a` | `f` | `o` | `t` |
| :-: | :-: | :-: | :-: | :-: | :-: |
| Silence | Noise | Animal | Escape | Photograph | Quit |

## Repository structure

```
.
├── agentes-python/
│   ├── executar.py               # entry point
│   ├── agentes/
│   │   ├── reactivo/             # agent, control and behaviours
│   │   └── deliberativo/         # agents, control, deliberation and world model
│   ├── bibliotecas/
│   │   ├── esquemas_reactivos/   # stimuli, responses and behaviour selection
│   │   ├── modelo_problema/      # state, operator and problem
│   │   ├── procura/              # breadth-, depth- and best-first search
│   │   ├── decisao_markov/       # MDP model, utility and policy
│   │   └── planeamento/          # planners based on search and on MDP
│   ├── exemplos/                 # library examples
│   ├── testes/                   # executable tests
│   └── sae/                      # simulator (third party)
├── jogo-java/src/
│   ├── agente/, ambiente/        # generic agent and environment
│   ├── maquinaestados/           # generic finite-state machine
│   └── jogo/                     # game environment, character and entry point
├── docs/                         # images
└── README.md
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

## Known limitations

- The utility function of `pdm` does not weight the discounted term by the transition probability. It matches the Bellman equation only for deterministic models, such as those included here.
- If the target selected by `pee` is unreachable, the agent stops, even if other targets are reachable.
- Planning blocks the simulator window. With `pdm` in environments 6 and 7 this takes about $4$ seconds.
- `reactivo` is not guaranteed to collect every target.

## Author

Bruno Pereira. Individual project for IASA, ISEL - DEETC, 2024/25. Supervised by Prof. Luís Morgado, whose course material the architecture follows.

The [SAE 2.0](agentes-python/sae) simulator is by Luís Morgado. It is included unmodified, with its author credited by an `@author` tag in every file. All rights remain with the author.
