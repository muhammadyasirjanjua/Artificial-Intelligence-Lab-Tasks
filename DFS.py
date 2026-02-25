
def dfs(graph, start, goal):
    
    stack = []
    stack.append((start, [start]))  # (node, path_to_node)
    
    # Keep track of visited nodes
    # IMPORTANT: Mark nodes as visited when ADDING to stack, not when popping
    visited = set()
    visited.add(start)  # Mark start as visited immediately
    
    # ============ STEP 2: Main Loop ============
    while stack:  # While there are nodes to explore
        
        # Get the LAST item from stack (LIFO - Last In First Out)
        current_node, path = stack.pop()  # pop() removes from END
        
        # ============ STEP 3: Goal Check ============
        if current_node == goal:
            return path  # Found it! Return the path
        
        # ============ STEP 4: Add Neighbors to Stack ============
        neighbors = graph.get(current_node, [])
        
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)  # Mark as visited NOW (prevents duplicates)
                new_path = path + [neighbor]  # Create new path
                stack.append((neighbor, new_path))  # Add to stack
    
    # ============ STEP 5: No Path Found ============
    return None


# ==================== BONUS: Recursive DFS ====================
def dfs_recursive(graph, current, goal, visited=None, path=None):
    # Initialize on first call
    if visited is None:
        visited = set()
    if path is None:
        path = []
    
    # Check if already visited (avoid cycles)
    if current in visited:
        return None
    
    # Mark current node as visited
    visited.add(current)
    path = path + [current]  # Add current to path (creates new list)
    
    # Goal check
    if current == goal:
        return path
    
    # Explore neighbors recursively
    for neighbor in graph.get(current, []):
        result = dfs_recursive(graph, neighbor, goal, visited, path)
        if result:  # If a path is found, return it
            return result
    
    # No path found from this node
    return None


# ==================== VISUALIZATION HELPER ====================
def dfs_with_trace(graph, start, goal):

    stack = [(start, [start])]
    visited = set()
    visited.add(start)
    step = 0
    
    print(f"\n{'='*60}")
    print(f"DFS TRACE: Finding path from '{start}' to '{goal}'")
    print(f"{'='*60}\n")
    
    while stack:
        step += 1
        current_node, path = stack.pop()
        
        print(f"Step {step}:")
        print(f"  Current Node: {current_node}")
        print(f"  Current Path: {' → '.join(path)}")
        print(f"  Stack: {[node for node, _ in stack]}")
        print(f"  Visited: {visited}")
        
        if current_node == goal:
            print(f"\n✓ GOAL FOUND! Final path: {' → '.join(path)}")
            print(f"{'='*60}\n")
            return path
        
        neighbors = graph.get(current_node, [])
        new_neighbors = [n for n in neighbors if n not in visited]
        
        if new_neighbors:
            print(f"  Adding neighbors: {new_neighbors}")
        else:
            print(f"  No unvisited neighbors (dead end, backtracking...)")
        
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                stack.append((neighbor, new_path))
        
        print()
    
    print(f"✗ No path found from '{start}' to '{goal}'")
    print(f"{'='*60}\n")
    return None


# ==================== TEST THE CODE ====================
if __name__ == "__main__":
    
    # Test Graph 1: Simple graph
    graph1 = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    print("="*60)
    print("TEST 1: Simple Graph")
    print("="*60)
    print("\nGraph structure:")
    for node, neighbors in graph1.items():
        print(f"  {node} → {neighbors}")
    
    print("\n" + "-"*60)
    result_iterative = dfs(graph1, 'A', 'F')
    result_recursive = dfs_recursive(graph1, 'A', 'F')
    
    print("\nRESULTS:")
    print(f"  DFS (Iterative): {' → '.join(result_iterative) if result_iterative else 'No path'}")
    print(f"  DFS (Recursive): {' → '.join(result_recursive) if result_recursive else 'No path'}")
    print(f"  Path length: {len(result_iterative) - 1 if result_iterative else 'N/A'} steps")
    
    # Note: DFS might find A → C → F (2 steps)
    # or A → B → E → F (3 steps) depending on exploration order
    
    print("\n" + "="*60)
    print("TEST 2: DFS with Trace (Educational)")
    print("="*60)
    dfs_with_trace(graph1, 'A', 'F')
    
    
    # Test Graph 2: No path exists
    graph2 = {
        'A': ['B'],
        'B': ['A'],
        'C': ['D'],
        'D': ['C']
    }
    
    print("="*60)
    print("TEST 3: Graph with No Path")
    print("="*60)
    print("\nGraph structure:")
    for node, neighbors in graph2.items():
        print(f"  {node} → {neighbors}")
    
    print("\n" + "-"*60)
    result = dfs(graph2, 'A', 'D')
    print(f"\nDFS Result (A to D): {result}")
    print("Expected: None (A and D are in disconnected components)")
    
    
    # Test Graph 3: Comparing DFS vs BFS
    from collections import deque
    
    def bfs(graph, start, goal):
        """BFS for comparison"""
        queue = deque([(start, [start])])
        visited = set([start])
        
        while queue:
            current, path = queue.popleft()
            if current == goal:
                return path
            for neighbor in graph.get(current, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        return None
    
    print("\n" + "="*60)
    print("TEST 4: DFS vs BFS Comparison")
    print("="*60)
    
    graph3 = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': ['E'],
        'E': []
    }
    
    print("\nGraph structure:")
    for node, neighbors in graph3.items():
        print(f"  {node} → {neighbors}")
    
    dfs_path = dfs(graph3, 'A', 'E')
    bfs_path = bfs(graph3, 'A', 'E')
    
