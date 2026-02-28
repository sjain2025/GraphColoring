## Overview

- **Graph coloring**: 4-color the US map so no two adjacent states share a color (classic map-coloring problem). Implemented in **Python** (full US + visualization) and **C#** (Western US subset), both using backtracking.
- **Grover's algorithm**: **Python** (Qiskit) implementation for quantum search using US state adjacency data.

## Project structure

```
SysLab/
├── graph_visualize.py    # Python: full US graph, backtracking, GeoPandas map
├── graph.cs              # C#: Western US graph, same backtracking algorithm
├── Graph.csproj          # .NET 8 C# project
├── requirements.txt     # Python dependencies
├── graph_coloring.png    # Output: 4-colored US map (from Python)
├── QiskitGrovers/        # Qiskit (Python) Grover's implementation
│   ├── main.py
│   ├── input.py
│   └── grovers_circuit.png
└── QSharpGrovers/        # Q# Grover's implementation
    ├── src/Main.qs
    └── ...
```

## Graph coloring (Python)

4-colors all US states (including DC and Puerto Rico) using backtracking, then draws the result on a real US map.

### Requirements

- Python 3.8+
- `geopandas`, `matplotlib`

### Setup & run

```bash
pip install -r requirements.txt
python graph_visualize.py
```

- Prints each state and its color to the console.
- Saves `graph_coloring.png` (4-colored US map) and opens it.

## Graph coloring (C#)

Same backtracking 4-coloring algorithm on a smaller graph (Western US: WA, OR, CA, NV, ID, UT, AZ, MT, WY, CO, NM).

### Requirements

- .NET 8 SDK

### Build & run

```bash
dotnet run
```

Prints each node (state abbreviation) and its assigned color.

## Grover's algorithm

- **Qiskit** (`QiskitGrovers/`): Python + Qiskit; uses US state adjacency data and can produce circuit diagrams (e.g. `grovers_circuit.png`).
- **Q#** (`QSharpGrovers/`): Q# project with full US state list and neighbor indices; run via the Q# / Azure Quantum tooling.

See each subfolder for its own run instructions and dependencies.