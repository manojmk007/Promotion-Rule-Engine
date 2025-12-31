import pytest
import os
import yaml
from rule_loader import RuleLoader
from config import Config

def test_load_rules(tmp_path):
    rules_path = tmp_path / "test_rules.yml"
    rules_data = {
        'version': 1,
        'rules': [{
            'name': 'Test Rule',
            'priority': 100,
            'conditions': [{
                'field': 'test_field',
                'operator': 'eq',
                'value': 'test_value'
            }],
            'promotion': {'id': 'test_promo'}
        }]
    }
    
    with open(rules_path, 'w') as f:
        yaml.dump(rules_data, f)
    
    loader = RuleLoader(str(rules_path))
    rules = loader.get_rules()
    
    assert rules['version'] == 1
    assert len(rules['rules']) == 1
    assert rules['rules'][0]['name'] == 'Test Rule'

def test_missing_file():
    loader = RuleLoader('non_existent.yml')
    rules = loader.get_rules()
    assert rules == Config.DEFAULT_RULES

def test_invalid_yaml(tmp_path):
    rules_path = tmp_path / "invalid.yml"
    with open(rules_path, 'w') as f:
        f.write("invalid: yaml: [")
    
    loader = RuleLoader(str(rules_path))
    rules = loader.get_rules()
    assert rules == Config.DEFAULT_RULES

def test_hot_reload(tmp_path):
    rules_path = tmp_path / "reload_rules.yml"
    with open(rules_path, 'w') as f:
        yaml.dump(Config.DEFAULT_RULES, f)
    
    loader = RuleLoader(str(rules_path))
    
    # Update rules
    new_rules = {'version': 2, 'rules': []}
    with open(rules_path, 'w') as f:
        yaml.dump(new_rules, f)
    
    loader.hot_reload()
    assert loader.get_rules()['version'] == 2