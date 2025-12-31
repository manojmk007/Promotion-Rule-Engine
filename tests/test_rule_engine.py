import pytest
from rule_engine import RuleEngine
from rule_loader import RuleLoader

@pytest.fixture
def rule_engine():
    loader = RuleLoader()
    return RuleEngine(loader)

def test_evaluate_high_priority_rule(rule_engine):
    player = {
        "spend_tier": "platinum",
        "days_since_last_purchase": 10,
        "player_level": 20,
        "country": "US"
    }
    result = rule_engine.evaluate(player)
    assert result['promotion']['id'] == "promo_1001"

def test_no_matching_rule(rule_engine):
    player = {
        "spend_tier": "bronze",
        "days_since_last_purchase": 2,
        "player_level": 3,
        "country": "FR"
    }
    assert rule_engine.evaluate(player) is None

def test_rule_precedence(rule_engine):
    player = {
        "spend_tier": "platinum",
        "days_since_last_purchase": 5,
        "player_level": 3,
        "days_since_signup": 2,
        "country": "US"
    }
    result = rule_engine.evaluate(player)
    # Should match "New Player Welcome" instead of "High Spender Offer"
    assert result['promotion']['id'] == "promo_1002"

def test_invalid_operator(rule_engine):
    player = {
        "spend_tier": "platinum",
        "player_level": "high"  # Should be number
    }
    assert rule_engine.evaluate(player) is None

def test_missing_attribute(rule_engine):
    player = {
        "country": "US"
    }
    assert rule_engine.evaluate(player) is None