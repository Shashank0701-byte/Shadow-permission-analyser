import pytest
from app.analysis.scoring import calculate_risk

def test_high_risk_score():
    """Deep chain with AdminAccess = high risk"""
    score = calculate_risk(
        privilege_level=3,
        path_count=5,
        chain_depth=4
    )
    assert score >= 8.0

def test_low_risk_score():
    """Shallow single path = low risk"""
    score = calculate_risk(
        privilege_level=1,
        path_count=1,
        chain_depth=1
    )
    assert score < 3.0
