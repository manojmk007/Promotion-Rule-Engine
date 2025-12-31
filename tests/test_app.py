import pytest
from app import app
from rule_loader import RuleLoader
from metrics import Metrics

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_promotion_evaluation(client):
    response = client.post('/promotion', json={
        "spend_tier": "platinum",
        "days_since_last_purchase": 10,
        "player_level": 20,
        "country": "US"
    })
    assert response.status_code == 200
    assert 'promotion' in response.json
    assert response.json['promotion']['id'] == "promo_1001"

def test_invalid_input(client):
    # Invalid country code
    response = client.post('/promotion', json={
        "country": "USA"
    })
    assert response.status_code == 400
    assert 'error' in response.json

def test_metrics_endpoint(client):
    # Generate some metrics
    client.post('/promotion', json={"country": "US"})
    client.post('/promotion', json={"player_level": 2})
    
    response = client.get('/metrics')
    assert response.status_code == 200
    metrics = response.json
    assert metrics['total_evaluations'] >= 2
    assert 'average_latency_ms' in metrics

def test_rule_reload(client):
    response = client.post('/admin/reload-rules')
    assert response.status_code == 200
    assert response.json['status'] == "Rules reloaded successfully"

def test_no_match_response(client):
    response = client.post('/promotion', json={
        "spend_tier": "bronze",
        "country": "FR"
    })
    assert response.status_code == 200
    assert response.json['promotion'] is None