from flask import Flask, request, jsonify
from rule_engine import RuleEngine
from rule_loader import RuleLoader
from metrics import Metrics
from exceptions import InvalidInputException
import time

app = Flask(__name__)
metrics = Metrics()
rule_loader = RuleLoader(r'C:\Users\manoj\Desktop\promotion project\rules.yml')
rule_engine = RuleEngine(rule_loader)

@app.route('/debug/rules', methods=['GET'])
def debug_rules():
    return jsonify({
        'loaded_rules': rule_loader.get_rules(),
        'active_rules': rule_engine.rules
    })

@app.route('/')
def home():
    return jsonify({
        'message': 'Promotion Engine Microservice',
        'endpoints': {
            'evaluate_promotion': {
                'method': 'POST',
                'url': '/promotion',
                'description': 'Evaluate player attributes against promotion rules',
                'example_request': {
                    'player_level': 15,
                    'spend_tier': 'gold',
                    'country': 'US',
                    'days_since_last_purchase': 3
                }
            },
            'metrics': {
                'method': 'GET',
                'url': '/metrics',
                'description': 'Get service performance metrics'
            },
            'reload_rules': {
                'method': 'POST',
                'url': '/admin/reload-rules',
                'description': 'Hot-reload rules without restarting'
            }
        }
    })

@app.route('/promotion', methods=['POST'])
def evaluate_promotion():
    start_time = time.perf_counter_ns()
    try:
        player_data = request.get_json()
        validate_input(player_data)
        
        promotion = rule_engine.evaluate(player_data)
        latency_ns = time.perf_counter_ns() - start_time
        
        metrics.record_evaluation(promotion is not None, latency_ns)
        
        return jsonify({
            'promotion': promotion,
            'rule_name': promotion['rule_name'] if promotion else None
        } if promotion else {'promotion': None})
    
    except Exception as e:
        metrics.record_evaluation(False, time.perf_counter_ns() - start_time)
        return jsonify({'error': str(e)}), 400

@app.route('/metrics', methods=['GET'])
def get_metrics():
    return jsonify(metrics.get_metrics())

@app.route('/admin/reload-rules', methods=['POST'])
def reload_rules():
    try:
        rule_loader.load_rules()
        rule_engine.rules = rule_loader.get_rules()
        return jsonify({'status': 'Rules reloaded successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def validate_input(player_data):
    if not player_data:
        raise InvalidInputException("Request body cannot be empty")
    
    if 'country' in player_data and player_data['country'] and len(player_data['country']) != 2:
        raise InvalidInputException("Country code must be 2 characters")

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)