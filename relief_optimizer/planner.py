import json
import time
from pathlib import Path

from .graph import WeightedGraph
from .knapsack import knapsack_01
from .models import ReliefItem
from .routing import nearest_neighbor_route
from .sorting import merge_sort


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def load_demo_data():
    supplies = json.loads((DATA / "supplies.json").read_text())
    roads = json.loads((DATA / "roads.json").read_text())

    items = [ReliefItem(**item) for item in supplies]

    graph = WeightedGraph()
    for road in roads:
        graph.add_edge(road["u"], road["v"], road["distance"])

    return items, graph


def plan_relief(items, graph, relief_center="BASE", capacity=30):
    timings = {}

    t = time.perf_counter()
    prioritized = merge_sort(items)
    timings["merge_sort_ms"] = (time.perf_counter() - t) * 1000

    t = time.perf_counter()
    max_value, selected, dp = knapsack_01(prioritized, capacity)
    timings["knapsack_ms"] = (time.perf_counter() - t) * 1000

    destinations = []
    for item in selected:
        if item.destination not in destinations:
            destinations.append(item.destination)

    t = time.perf_counter()
    route, route_distance, paths = nearest_neighbor_route(
        graph, relief_center, destinations
    )
    timings["routing_ms"] = (time.perf_counter() - t) * 1000

    return {
        "prioritized": prioritized,
        "selected": selected,
        "max_value": max_value,
        "dp": dp,
        "route": route,
        "route_distance": route_distance,
        "paths": paths,
        "timings": timings,
    }


def format_report(result, capacity):
    selected_weight = sum(x.weight for x in result["selected"])

    lines = [
        "",
        "=" * 72,
        "             DISASTER RELIEF LOGISTICS OPTIMIZER",
        "=" * 72,
        "",
        "PHASE 1 — SUPPLY PRIORITIZATION (MERGE SORT)",
        "-" * 72,
    ]

    for i, item in enumerate(result["prioritized"], 1):
        lines.append(
            f"{i:>2}. {item.item_id:<4} {item.name:<18} "
            f"dest={item.destination:<4} deadline={item.deadline:<2} "
            f"urgency={item.urgency:<2} weight={item.weight:<2} value={item.value}"
        )

    lines += [
        "",
        "PHASE 2 — TRUCK LOAD SELECTION (0/1 KNAPSACK + DP)",
        "-" * 72,
        f"Truck capacity : {capacity} kg",
        f"Selected weight: {selected_weight} kg",
        f"Utilization    : {selected_weight / capacity * 100:.1f}%",
        f"Maximum value  : {result['max_value']}",
        "Loaded items   : " + ", ".join(x.item_id for x in result["selected"]),
        "",
        "PHASE 3 — SHORTEST PATHS (DIJKSTRA)",
        "-" * 72,
    ]

    seen = set()
    for (source, target), path in result["paths"].items():
        if target == source or (source, target) in seen:
            continue
        seen.add((source, target))
        lines.append(
            f"{source} -> {target}: {path.distance:.1f} km | "
            f"{' -> '.join(path.path)}"
        )

    lines += [
        "",
        "PHASE 4 — MULTI-STOP RELIEF TOUR (NEAREST-NEIGHBOR TSP)",
        "-" * 72,
        f"Route         : {' -> '.join(result['route'])}",
        f"Total distance: {result['route_distance']:.1f} km",
        "",
        "PHASE 5 — RUNTIME",
        "-" * 72,
    ]

    for name, value in result["timings"].items():
        lines.append(f"{name:<18}: {value:.4f} ms")

    lines += [
        "",
        "Planning status: COMPLETE",
        "=" * 72,
    ]
    return "\n".join(lines)


def run_demo():
    items, graph = load_demo_data()
    result = plan_relief(items, graph)
    print(format_report(result, 30))
