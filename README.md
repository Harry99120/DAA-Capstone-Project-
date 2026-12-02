# Disaster Relief Logistics Optimizer 🚑

A Python DAA capstone project that plans the delivery of emergency relief supplies to affected locations.

## DAA techniques integrated

1. **Merge Sort** — prioritizes relief packages by urgency/deadline, then priority and value.
2. **0/1 Knapsack using Dynamic Programming** — selects the most valuable set of packages that fits the truck capacity.
3. **Dijkstra's Algorithm** — finds shortest road paths between the relief center and affected zones.
4. **Nearest-Neighbor TSP Approximation** — creates a practical multi-stop delivery tour without solving exact TSP.
5. **Runtime Benchmarking** — measures algorithm performance on increasing input sizes.

This is intentionally a different application domain from a courier/parcel planner: it models emergency relief logistics after a disaster.

## Requirements

- Python 3.10+
- Optional: matplotlib for the runtime graph

Install optional dependency:

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Run benchmark

```bash
python benchmark.py
```

The benchmark writes:

- `outputs/runtime_results.csv`
- `outputs/runtime_chart.png` (if matplotlib is installed)

## Project structure

```text
Disaster-Relief-Logistics-Optimizer/
├── relief_optimizer/
│   ├── __init__.py
│   ├── models.py
│   ├── sorting.py
│   ├── knapsack.py
│   ├── graph.py
│   ├── routing.py
│   └── planner.py
├── data/
│   ├── supplies.json
│   └── roads.json
├── tests/
│   └── test_algorithms.py
├── docs/
│   └── PROJECT_REPORT.md
├── outputs/
├── benchmark.py
├── main.py
├── requirements.txt
└── README.md
```

## Viva quick explanation

**Merge Sort:** emergency supplies are sorted so the most urgent items appear first.

**Knapsack:** the truck has limited capacity, so we cannot take every item. DP finds the maximum-value combination within the capacity.

**Dijkstra:** roads have non-negative travel distances, so Dijkstra finds the shortest path between locations.

**Nearest Neighbor:** after shortest-path distances are available, the planner repeatedly visits the nearest unvisited affected zone. This is a fast approximation to TSP, not a guaranteed optimal solution.

**Why not exact TSP?** Exact TSP becomes expensive as the number of locations grows. A heuristic gives a useful route quickly.

**Important limitation:** the prototype treats road distance as the routing weight. It does not model live traffic, road closures, vehicle fleets, or time windows.

## Demonstration

Run:

```bash
python main.py
```

Then explain the output in this order:

1. sorted relief supplies
2. DP packing decision
3. Dijkstra shortest paths
4. final relief tour
5. runtime measurements

Then run:

```bash
python benchmark.py
```

to demonstrate performance testing.
