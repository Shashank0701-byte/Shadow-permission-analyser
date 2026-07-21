from collections import deque

def find_escalation_paths(graph: dict, start: str) -> list[list[str]]:
    """ Find all paths in a graph from a starting node to any leaf node.
    This is a standalone traversal engine useful for unit testing.
    """
    if start not in graph:
        return []
    
    paths = []
    # Using BFS to find all paths
    queue = deque([[start]])
    
    while queue:
        path = queue.popleft()
        node = path[-1]
        
        # If node is a leaf or has no neighbors, it's an end of a path
        neighbors = graph.get(node, [])
        if not neighbors:
            if len(path) > 1: # Only include paths with at least one hop
                paths.append(path)
            continue
            
        for neighbor in neighbors:
            if neighbor not in path: # Avoid cycles
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
                
    return paths
