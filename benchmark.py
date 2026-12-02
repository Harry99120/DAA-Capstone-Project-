import csv
import random
import time
from pathlib import Path

from relief_optimizer.graph import WeightedGraph
from relief_optimizer.knapsack import knapsack_01
from relief_optimizer.models import ReliefItem
from relief_optimizer.routing import nearest_neighbor_route
from relief_optimizer.sorting import merge_sort


OUT = Path("outputs")
OUT.mkdir(exist_ok=True)


def build_items(n, seed=7):
    rng = random.Random(seed)
    destinations = [f"Z{i}" for i in range(1, max(4, n // 3) + 1)]
    return [
        ReliefItem(
            f"S{i}", f"Supply-{i}", rng.choice(destinations),
            rng.randint(1, 8), rng.randint(20, 120),
            rng.randint(1, 5), rng.randint(1, 30)
        )
        for i in range(n)
    ]


def build_graph(n, seed=7):
    rng = random.Random(seed)
    nodes = ["BASE"] + [f"Z{i}" for i in range(1, max(4, n // 3) + 1)]
    graph = WeightedGraph()

    for a, b in zip(nodes, nodes[1:]):
        graph.add_edge(a, b, rng.randint(3, 15))

    for _ in range(len(nodes) * 2):
        a, b = rng.sample(nodes, 2)
        graph.add_edge(a, b, rng.randint(2, 20))

    return graph, nodes


def elapsed(function):
    start = time.perf_counter()
    function()
    return (time.perf_counter() - start) * 1000


def main():
    sizes = [10, 20, 40, 80, 120, 160]
    rows = []

    print("\nDISASTER RELIEF LOGISTICS — PERFORMANCE TEST\n")
    print(f"{'N':>6} {'Merge Sort':>14} {'Knapsack':>14} {'Routing':>14}")

    for n in sizes:
        items = build_items(n)
        graph, nodes = build_graph(n)
        destinations = list(dict.fromkeys(x.destination for x in items))[:8]
        capacity = max(15, n // 2)

        sort_ms = elapsed(lambda: merge_sort(items))
        dp_ms = elapsed(lambda: knapsack_01(items, capacity))
        route_ms = elapsed(lambda: nearest_neighbor_route(graph, "BASE", destinations))

        row = {
            "input_size": n,
            "merge_sort_ms": sort_ms,
            "knapsack_ms": dp_ms,
            "routing_ms": route_ms,
        }
        rows.append(row)
        print(f"{n:>6} {sort_ms:>14.4f} {dp_ms:>14.4f} {route_ms:>14.4f}")

    csv_path = OUT / "runtime_results.csv"
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    try:
        import matplotlib.pyplot as plt

        x = [r["input_size"] for r in rows]
        plt.figure(figsize=(9, 5))
        plt.plot(x, [r["merge_sort_ms"] for r in rows], marker="o", label="Merge Sort")
        plt.plot(x, [r["knapsack_ms"] for r in rows], marker="o", label="0/1 Knapsack")
        plt.plot(x, [r["routing_ms"] for r in rows], marker="o", label="Routing")
        plt.xlabel("Input size")
        plt.ylabel("Runtime (ms)")
        plt.title("DAA Algorithm Runtime Comparison")
        plt.grid(True, alpha=0.25)
        plt.legend()
        plt.tight_layout()
        plt.savefig(OUT / "runtime_chart.png", dpi=180)
        plt.close()
        print(f"\nChart saved to {OUT / 'runtime_chart.png'}")
    except ImportError:
        print("\nmatplotlib not installed; CSV benchmark was still generated.")

    print(f"CSV saved to {csv_path}")


if __name__ == "__main__":
    main()
