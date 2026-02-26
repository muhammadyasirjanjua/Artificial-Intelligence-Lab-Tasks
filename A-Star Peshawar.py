import heapq

# ─────────────────────────────────────────
#  GRAPH — Dictionary of dictionaries
#  edge weight = distance + traffic penalty
#  Low=+1  Medium=+3  High=+6
# ─────────────────────────────────────────
graph = {
    "FAST"            : {"University Road": 2.5, "Board Bazaar": 3.0, "Ring Road": 5.0},
    "Board Bazaar"    : {"FAST": 3.0, "University Road": 4.0, "Saddar": 8.5},
    "University Road" : {"FAST": 2.5, "Board Bazaar": 4.0, "Tehkal": 3.0, "Saddar": 6.0},
    "Tehkal"          : {"University Road": 3.0, "Hashtnagri": 6.5},
    "Saddar"          : {"Board Bazaar": 8.5, "University Road": 6.0, "Hashtnagri": 4.5, "Gulbahar": 8.0},
    "Hashtnagri"      : {"Tehkal": 6.5, "Saddar": 4.5, "LRH": 2.0},
    "Ring Road"       : {"FAST": 5.0, "Gulbahar": 4.0},
    "Gulbahar"        : {"Ring Road": 4.0, "Saddar": 8.0, "LRH": 5.0},
    "LRH"             : {"Hashtnagri": 2.0, "Gulbahar": 5.0},
}

#  HEURISTIC — Dictionary
#  straight-line distance to LRH (km)

heuristic = {
    "FAST"            : 6.5,
    "Board Bazaar"    : 4.0,
    "University Road" : 5.0,
    "Tehkal"          : 5.5,
    "Saddar"          : 3.0,
    "Hashtnagri"      : 1.0,
    "Ring Road"       : 6.0,
    "Gulbahar"        : 2.5,
    "LRH"             : 0.0,
}


#  A* SEARCH
#  uses heapq as priority queue
#  returns optimal path and total cost

def astar(graph, heuristic, start, goal):

    # Each entry in the heap: (f, g, node, path)
    # f = g + h  →  total estimated cost
    # g          →  actual cost from start to node
    open_list = []
    heapq.heappush(open_list, (heuristic[start], 0, start, [start]))

    # Dictionary to store best g-value found for each node
    best_g = {start: 0}

    # Set of fully explored nodes
    closed = set()

    while open_list:

        # Pop node with lowest f value
        f, g, current, path = heapq.heappop(open_list)

        # Skip if already explored
        if current in closed:
            continue

        closed.add(current)

        # Goal reached — return result
        if current == goal:
            return path, round(g, 2)

        # Explore each neighbor
        for neighbor, edge_cost in graph[current].items():

            if neighbor in closed:
                continue

            new_g = g + edge_cost
            new_f = new_g + heuristic[neighbor]

            # Only add to heap if this path is better
            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                heapq.heappush(open_list, (new_f, new_g, neighbor, path + [neighbor]))

    return None, float("inf")  # no path found



#  MAIN

start = "FAST"
goal  = "LRH"

path, total_cost = astar(graph, heuristic, start, goal)

print("Optimal Path :", " → ".join(path))
print("Total Cost   :", total_cost)
