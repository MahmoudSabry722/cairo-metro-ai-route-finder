import time
import heapq
import math
from collections import deque
from metro_data import COORDINATES


def heuristic(station_a, station_b):
    """حساب المسافة الإقليدية كـ Heuristic لخوارزمية A*"""
    x1, y1 = COORDINATES.get(station_a, (0, 0))
    x2, y2 = COORDINATES.get(station_b, (0, 0))
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2) * 1.5


def calculate_path_stats(path):
    """حساب عدد المحطات وعدد التبديلات والوقت التقديري للمسار"""
    if not path:
        return 0, 0, 0
    total_time = 0
    transfers = 0
    for i in range(1, len(path)):
        prev_st, prev_line = path[i - 1]
        curr_st, curr_line = path[i]
        if prev_line != curr_line:
            transfers += 1
            total_time += 5  # وقت التبديل
        else:
            total_time += 2  # وقت الانتقال بين محطتين
    unique_stations = []
    for st, _ in path:
        if not unique_stations or unique_stations[-1] != st:
            unique_stations.append(st)
    return len(unique_stations), transfers, total_time


def bfs_search(graph, station_to_lines, start_station, goal_station):
    """خوارزمية BFS (Uninformed Search) لإيجاد أقل عدد من الخطوات"""
    t0 = time.perf_counter()
    queue = deque()
    visited = set()

    for line in station_to_lines[start_station]:
        start_node = (start_station, line)
        queue.append((start_node, [start_node]))
        visited.add(start_node)

    nodes_explored = 0

    while queue:
        current, path = queue.popleft()
        nodes_explored += 1

        if current[0] == goal_station:
            exec_time = (time.perf_counter() - t0) * 1000
            stations_count, transfers, est_time = calculate_path_stats(path)
            return {
                "path": path,
                "stations_count": stations_count,
                "transfers": transfers,
                "est_time": est_time,
                "nodes_explored": nodes_explored,
                "exec_time_ms": exec_time,
            }

        for neighbor, _ in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None


def astar_search(graph, station_to_lines, start_station, goal_station):
    """خوارزمية A* (Informed Search) لإيجاد أسرع مسار بالوقت مع حساب التبديلات"""
    t0 = time.perf_counter()
    pq = []
    best_cost = {}

    for line in station_to_lines[start_station]:
        start_node = (start_station, line)
        h = heuristic(start_station, goal_station)
        heapq.heappush(pq, (h, 0, start_node, [start_node]))
        best_cost[start_node] = 0

    nodes_explored = 0

    while pq:
        f, g, current, path = heapq.heappop(pq)
        nodes_explored += 1

        if current[0] == goal_station:
            exec_time = (time.perf_counter() - t0) * 1000
            stations_count, transfers, est_time = calculate_path_stats(path)
            return {
                "path": path,
                "stations_count": stations_count,
                "transfers": transfers,
                "est_time": est_time,
                "nodes_explored": nodes_explored,
                "exec_time_ms": exec_time,
            }

        if g > best_cost.get(current, float("inf")):
            continue

        for neighbor, cost in graph.get(current, []):
            new_g = g + cost
            if new_g < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_g
                new_f = new_g + heuristic(neighbor[0], goal_station)
                heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))

    return None