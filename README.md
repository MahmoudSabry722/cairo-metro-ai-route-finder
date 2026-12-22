# Cairo Metro Route Finder

A simple Python app I built for my Artificial Intelligence course (Level 4, CS — Thebes Academy). It models Cairo Metro Lines 1, 2, and 3 as a weighted graph and compares **BFS** and **A*** to find routes between any two stations.

## What it does
- Pick a start and destination station and compare **BFS** vs **A*** side by side.
- Accounts for travel time (~2 min between stations) and transfers (~5 min at interchange stations like El-Shohadaa, Sadat, Attaba, and Nasser).
- Shows total stops, transfers, estimated time, nodes explored, and execution time in `ms`.
- Displays the route as a color-coded timeline based on the real line colors, plus a bar chart comparing the number of nodes explored.
- Runs in the browser with Streamlit, or in a standalone desktop window with `pywebview`.

## Algorithms
- **BFS (Uninformed):** Finds the route with the fewest stops. It doesn't use any heuristic or edge weights.
- **A* (Informed):** Finds the fastest route including transfer penalties, using Euclidean distance between approximate station coordinates as the heuristic.

## Files
- `app.py` — Streamlit UI, custom CSS, timeline view, and comparison chart.
- `algorithms.py` — BFS and A* implementations and metrics calculation.
- `metro_data.py` — Station lists, approximate coordinates, and graph builder.
- `run_desktop.py` — Launcher script to open the app as a desktop window.
- `requirements.txt` — Required Python packages.
