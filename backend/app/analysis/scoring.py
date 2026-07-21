def calculate_risk(privilege_level: int, path_count: int, chain_depth: int) -> float:
    """ Compute a risk score based on privilege level, path count, and chain depth.
    
    Formula:
    score = (privilege_level * 1.5) + (path_count * 0.2) + (chain_depth * 0.8)
    
    Assumptions (for normalization/testing):
    - high: (3, 5, 4) -> 8.7
    - low: (1, 1, 1) -> 2.5
    """
    raw_score = (privilege_level * 1.5) + (path_count * 0.2) + (chain_depth * 0.8)
    return round(min(raw_score, 10.0), 2)
