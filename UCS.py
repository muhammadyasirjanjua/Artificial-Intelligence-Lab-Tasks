"""
=============================================================================
UNIFORM COST SEARCH (UCS) - Complete Implementation
=============================================================================
Author: For FAST NUCES AI Lab
Purpose: Find the CHEAPEST path (lowest total cost) from start to goal

HOW UCS WORKS (Simple Explanation):
1. Start with cost = 0
2. Always expand the node with LOWEST total cost
3. For each neighbor: new_cost = current_cost + edge_cost
4. Keep track of best cost to each node
5. First time we reach goal = we have cheapest path!

KEY DIFFERENCE FROM BFS:
- BFS: Treats all edges as cost 1 (just counts steps)
- UCS: Each edge can have different cost (finds cheapest path)

REAL WORLD USES:
- Google Maps finding fastest route (cost = time)
- Network routing finding cheapest path (cost = bandwidth usage)
- Game AI finding optimal path (cost = energy used)
=============================================================================
"""

import heapq  # Python's built-in priority queue

def ucs(graph, start, goal):
    """
    Find the CHEAPEST path from start to goal.
    
    Parameters:
        graph: Dictionary where graph[node] = [(neighbor1, cost1), (neighbor2, cost2), ...]
        start: Starting node
        goal: Target node
    
    Returns:
        Tuple of (total_cost, path) or (infinity, None) if no path
    """
    
    # ============ STEP 1: Setup Priority Queue ============
    # Priority queue entries: (total_cost, path)
    # heapq always gives us the SMALLEST value first
    priority_queue = []
    heapq.heappush(priority_queue, (0, [start]))  # (cost=0, path=[start])
    
    # Track best cost to reach each node
    best_cost = {start: 0}
    
    # ============ STEP 2: Main Loop ============
    while priority_queue:
        
        # Get node with LOWEST cost
        current_cost, path = heapq.heappop(priority_queue)
        current_node = path[-1]  # Last node in path
        
        # ============ STEP 3: Goal Check ============
        if current_node == goal:
            return (current_cost, path)  # Found cheapest path!
        
        # Skip if we already found a better path to this node
        if current_cost > best_cost.get(current_node, float('inf')):
            continue
        
        # ============ STEP 4: Explore Neighbors ============
        for neighbor, edge_cost in graph.get(current_node, []):
            new_cost = current_cost + edge_cost
            
            # Only add if this is a better path to neighbor
            if new_cost < best_cost.get(neighbor, float('inf')):
                best_cost[neighbor] = new_cost
                new_path = path + [neighbor]
                heapq.heappush(priority_queue, (new_cost, new_path))
    
    # No path found
    return (float('inf'), None)


# ==================== TEST THE CODE ====================
if __name__ == "__main__":
    
    # Weighted graph: each edge has a cost (travel time in hours)
    # Format: 'City': [(neighbor, cost), ...]
    graph = {
        'Peshawar': [('Islamabad', 2), ('Mardan', 1)],
        'Islamabad': [('Peshawar', 2), ('Lahore', 5), ('Murree', 1)],
        'Mardan': [('Peshawar', 1), ('Swabi', 1)],
        'Swabi': [('Mardan', 1), ('Islamabad', 2)],
        'Lahore': [('Islamabad', 5), ('Multan', 4)],
        'Murree': [('Islamabad', 1)],
        'Multan': [('Lahore', 4), ('Karachi', 8)],
        'Karachi': [('Multan', 8)]
    }
    
    cost, path = ucs(graph, 'Peshawar', 'Karachi')
    
    if path:
        print("✓ Cheapest path found!")
        print("  Path:", " → ".join(path))
        print("  Total cost:", cost, "hours")
    else:
        print("✗ No path exists!")
    
    # Expected Output:
    # ✓ Cheapest path found!
    #   Path: Peshawar → Islamabad → Lahore → Multan → Karachi
    #   Total cost: 19 hours