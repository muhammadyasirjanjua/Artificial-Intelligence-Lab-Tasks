
from collections import deque  # deque is a fast queue in Python

def bfs(graph, start, goal):
    
    # ============ STEP 1: Setup ============
    # Create a queue. Each item is (current_node, path_to_get_here)
    queue = deque()
    queue.append( (start, [start]) )  # Start with initial node
    
    # Keep track of visited nodes so we don't visit twice
    visited = set()
    visited.add(start)
    
    # ============ STEP 2: Main Loop ============
    while len(queue) > 0:  # While there are nodes to explore
        
        # Get the FIRST item from queue (FIFO)
        current_node, path = queue.popleft()
        
        # ============ STEP 3: Goal Check ============
        if current_node == goal:
            return path  # Found it! Return the path
        
        # ============ STEP 4: Explore Neighbors ============
        # Get all neighbors of current node
        neighbors = graph.get(current_node, [])
        
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)  # Mark as visited
                new_path = path + [neighbor]  # Create new path
                queue.append( (neighbor, new_path) )  # Add to queue
    
    # ============ STEP 5: No Path Found ============
    return None


# ==================== TEST THE CODE ====================
if __name__ == "__main__":
    
    # Create a sample graph (like a map of cities)
    graph = {
       'A':['B','C'],
       'B':['A','D','E'],
       'C':['A','D'],
       'D':['B','C','F'],
       'E':['B','F'],
       'F':['D','E']
    }
    
    # Find shortest path from Peshawar to Karachi
    start = 'A'
    goal = 'F'
    
    result = bfs(graph, start, goal)
    
    if result:
        print("✓ Path found!")
        print("  Path:", " → ".join(result))
        print("  Steps:", len(result) - 1)
    else:
        print("✗ No path exists!")
    
    # Expected Output:
    # ✓ Path found!
    #   Path: Peshawar → Islamabad → Lahore → Multan → Karachi
    #   Steps: 4