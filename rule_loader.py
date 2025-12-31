import yaml
import os
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class RuleLoader:
    def __init__(self, rules_path):
        self.rules_path = rules_path
        self.rules = {'version': 1, 'rules': []}
        self.load_rules()
    
    def load_rules(self):
        logger.info(f"Loading rules from: {self.rules_path}")
        
        if not os.path.exists(self.rules_path):
            logger.error(f"Rules file not found at: {self.rules_path}")
            return
        
        try:
            with open(self.rules_path, 'r') as f:
                loaded = yaml.safe_load(f) or {}
                self.rules = {
                    'version': loaded.get('version', 1),
                    'rules': loaded.get('rules', [])
                }
            logger.info(f"Successfully loaded {len(self.rules['rules'])} rules")
        except Exception as e:
            logger.error(f"Error loading rules: {str(e)}")
            self.rules = {'version': 1, 'rules': []}

    def get_rules(self):
        return self.rules