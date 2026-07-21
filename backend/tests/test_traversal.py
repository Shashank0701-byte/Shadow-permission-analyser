import pytest
from app.analysis.traversal import find_escalation_paths

def test_direct_escalation():
    """Intern has direct path to AdminRole"""
    graph = {
        "Intern": ["DevRole"],
        "DevRole": ["AdminRole"],
        "AdminRole": ["AdministratorAccess"]
    }
    paths = find_escalation_paths(graph, start="Intern")
    assert len(paths) > 0
    # Our traversal returns a list of paths (node chains)
    # The last node in the chain should be AdministratorAccess
    assert "AdministratorAccess" in paths[0]
    assert paths[0] == ["Intern", "DevRole", "AdminRole", "AdministratorAccess"]

def test_no_escalation_path():
    """Isolated node has no escalation"""
    graph = {"ReadOnlyUser": []}
    paths = find_escalation_paths(graph, start="ReadOnlyUser")
    assert paths == []

def test_multi_hop_chain():
    """Detects 3-hop escalation correctly"""
    graph = {
        "Intern": ["Role1"],
        "Role1": ["Role2"],
        "Role2": ["S3FullAccess"]
    }
    paths = find_escalation_paths(graph, start="Intern")
    # Path is [Intern, Role1, Role2, S3FullAccess] which has 3 hops (4 nodes)
    assert any(len(p) >= 4 for p in paths)
