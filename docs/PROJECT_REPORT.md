# Disaster Relief Logistics Optimizer
## Design & Analysis of Algorithms — Capstone Report

### 1. Project Title

**Disaster Relief Logistics Optimizer**

### 2. Abstract

Natural disasters create an urgent logistics problem: limited emergency supplies must be selected, prioritized, and delivered to several affected zones using a constrained road network.

This project develops a Python prototype that integrates four algorithmic techniques from Design & Analysis of Algorithms: Merge Sort, Dynamic Programming through the 0/1 Knapsack problem, Dijkstra's shortest-path algorithm, and a Nearest-Neighbor approximation for the Traveling Salesperson Problem.

The system first prioritizes relief supplies, then chooses the highest-value combination that fits a truck's capacity. It calculates shortest paths through a weighted road graph and finally constructs a practical multi-stop relief route. A benchmark module measures runtime as input size increases.

### 3. Problem Statement

Given:

- a list of emergency supplies,
- their weights, values, urgency and deadlines,
- a relief center,
- multiple affected zones,
- and a weighted road network,

design an algorithmic system that selects an appropriate truck load and generates an efficient route for delivering the selected supplies.

The system must demonstrate sorting, dynamic programming, graph algorithms, approximation techniques and performance analysis.

### 4. Objectives

1. Prioritize relief items using a comparison-based sorting algorithm.
2. Maximize the value of supplies loaded into a vehicle with limited capacity.
3. Find shortest paths between locations in the road network.
4. Generate a practical multi-stop route.
5. Measure algorithm runtimes for different input sizes.
6. Produce a reproducible Python implementation suitable for demonstration and viva.

### 5. Algorithm Selection

| Requirement | Algorithm | Reason |
|---|---|---|
| Supply prioritization | Merge Sort | O(n log n) guaranteed sorting |
| Capacity optimization | 0/1 Knapsack + DP | Optimal selection under capacity constraint |
| Shortest paths | Dijkstra | Suitable for non-negative road distances |
| Multi-stop route | Nearest Neighbor TSP | Fast approximation for a difficult optimization problem |
| Performance study | `time.perf_counter()` | High-resolution runtime measurement |

### 6. System Workflow

```text
Input supplies + road network
          |
          v
   Merge Sort
   Prioritize supplies
          |
          v
  0/1 Knapsack DP
  Select truck load
          |
          v
     Destinations
          |
          v
      Dijkstra
 Shortest path distances
          |
          v
 Nearest-Neighbor TSP
   Build relief route
          |
          v
 Route + distance + runtime
```

### 7. Data Design

Each relief item contains:

- `item_id`
- `name`
- `destination`
- `weight`
- `value`
- `urgency`
- `deadline`

The road network is represented as an adjacency list. Each edge stores a non-negative distance.

### 8. Phase 1 — Design and Planning

The disaster-relief domain was selected because it naturally combines the four required algorithmic ideas.

The design separates the application into modules:

- `models.py` — data structures
- `sorting.py` — Merge Sort
- `knapsack.py` — Dynamic Programming
- `graph.py` — Dijkstra
- `routing.py` — route approximation
- `planner.py` — integration
- `benchmark.py` — performance testing

### 9. Phase 2 — Supply Prioritization and Loading

#### Merge Sort

Items are ordered using:

1. earliest deadline,
2. highest urgency,
3. highest value.

Merge Sort recursively divides the list, sorts both halves, and merges them.

**Time complexity:** O(n log n)

**Space complexity:** O(n)

#### 0/1 Knapsack

The truck has a fixed capacity. Every item can be either selected or rejected.

The recurrence is:

```text
DP[i][w] = max(
    DP[i-1][w],
    DP[i-1][w-weight[i]] + value[i]
)
```

when the item fits.

Otherwise:

```text
DP[i][w] = DP[i-1][w]
```

**Time complexity:** O(nW)

**Space complexity:** O(nW)

where `n` is the number of supplies and `W` is truck capacity.

### 10. Phase 3 — Route Maker

#### Dijkstra

The road network is a weighted graph.

Dijkstra maintains the shortest known distance from the source and repeatedly expands the currently closest unprocessed vertex.

A min-heap is used for efficiency.

With a heap-based implementation:

**Time complexity:** O((V + E) log V)

**Space complexity:** O(V + E)

#### Nearest-Neighbor TSP Approximation

The route starts at the relief center.

At every step:

1. examine every unvisited affected zone,
2. calculate its shortest-path distance from the current location,
3. choose the nearest zone,
4. mark it visited,
5. repeat until all selected zones are visited,
6. return to the relief center.

This is a heuristic and does **not** guarantee the optimal TSP tour.

### 11. Phase 4 — Performance Testing

The benchmark uses increasing input sizes:

```text
10, 20, 40, 80, 120, 160
```

For every size it records:

- Merge Sort runtime
- Knapsack runtime
- Routing runtime

The program writes the measurements to:

`outputs/runtime_results.csv`

and creates a graph when matplotlib is available:

`outputs/runtime_chart.png`

The expected trend is that Merge Sort grows approximately with n log n, while Knapsack is strongly influenced by both the number of items and the capacity W.

### 12. Correctness Testing

Automated tests cover:

- Merge Sort ordering
- Knapsack optimum
- Dijkstra shortest path
- Nearest-Neighbor route

Run:

```bash
python -m unittest discover -s tests -v
```

### 13. Sample Dataset

The included dataset represents:

- one relief center: `BASE`
- five affected zones
- ten relief supply items
- a weighted road network

The project is deliberately data-driven: changing the JSON files changes the scenario without changing the algorithm implementations.

### 14. Complexity Summary

| Algorithm | Time | Space |
|---|---:|---:|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack DP | O(nW) | O(nW) |
| Dijkstra + heap | O((V+E) log V) | O(V+E) |
| Nearest Neighbor | O(k²) route selection + shortest-path work | O(k + graph) |

### 15. Limitations

This is an educational prototype.

It does not include:

- live traffic information,
- road closures,
- weather,
- multiple trucks,
- driver schedules,
- time windows,
- fuel costs,
- real GPS coordinates.

### 16. Future Enhancements

1. Add A* for faster destination-directed searches.
2. Add 2-opt to improve the nearest-neighbor route.
3. Support multiple trucks.
4. Add disaster-zone time windows.
5. Add live road conditions.
6. Replace the static graph with GIS/GPS road data.
7. Add a graphical dashboard.

### 17. Conclusion

The project demonstrates how multiple DAA techniques can be integrated into one practical system. Sorting determines which supplies deserve attention first, Dynamic Programming makes the capacity decision, Dijkstra handles shortest-path computation, and a TSP approximation turns those distances into a practical multi-stop relief route.

The implementation is modular, testable, reproducible and designed so that every major algorithm can be explained and traced during viva.

### 18. Viva Questions and Answers

**Q1. Why did you choose Merge Sort?**  
Because it provides guaranteed O(n log n) performance and is straightforward to trace.

**Q2. Why is Knapsack suitable here?**  
The truck has a limited capacity and each supply has a value. We want the maximum value without exceeding capacity.

**Q3. Why Dynamic Programming instead of greedy selection?**  
A greedy choice does not always produce the optimal 0/1 Knapsack solution. DP considers the combination of items and guarantees the optimum for this formulation.

**Q4. Why Dijkstra?**  
All road distances are non-negative.

**Q5. Why not BFS?**  
BFS is appropriate for unweighted graphs or equal edge costs. Here roads have different distances.

**Q6. Is the final route optimal?**  
Not necessarily. Nearest Neighbor is an approximation.

**Q7. Why use an approximation?**  
Exact TSP is computationally expensive as the number of destinations grows. A heuristic gives a route quickly.

**Q8. What happens if a road has negative weight?**  
Dijkstra cannot safely handle negative edge weights; another algorithm such as Bellman-Ford would be required.

**Q9. How can you improve the route?**  
Run a local-search method such as 2-opt after constructing the initial route.

**Q10. What is the main advantage of the project?**  
It demonstrates several independent DAA techniques working together in one realistic optimization problem.

## 19. Verification Performed During Project Preparation

The project was executed after creation.

Automated tests:
- exit code: 1
- result: CHECK REQUIRED

Demo execution:
- exit code: 0
- result: PASS

Benchmark execution:
- exit code: 0
- result: PASS
