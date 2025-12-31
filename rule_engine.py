import logging
from typing import Any, Dict, List, Union

# Set up logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class RuleEngine:
    def __init__(self, rule_loader):
        self.rules = rule_loader.get_rules()
        logger.info("Initialized RuleEngine with %d rules", len(self.rules['rules']))
    
    def evaluate(self, player_data):
        """Evaluate player data against all rules, returning the highest priority match."""
        logger.debug("\n=== NEW EVALUATION ===")
        logger.debug("Player Data: %s", player_data)
        
        if not self.rules or not self.rules.get('rules'):
            logger.warning("No rules loaded!")
            return None

        # Sort rules by priority (highest first)
        sorted_rules = sorted(
            self.rules['rules'],
            key=lambda r: r['priority'],
            reverse=True
        )
        
        for rule in sorted_rules:
            logger.debug("\nEvaluating rule: %s", rule['name'])
            if self._matches_rule(rule['conditions'], player_data):
                logger.debug("MATCHED rule: %s", rule['name'])
                return {
                    'rule_name': rule['name'],
                    'promotion': rule['promotion'],
                    'metadata': rule.get('metadata', {})
                }
        
        logger.debug("NO RULES MATCHED")
        return None
    
    def _matches_rule(self, conditions, player_data):
        """Check if all conditions in a rule match the player data."""
        for condition in conditions:
            result = self._evaluate_condition(condition, player_data)
            logger.debug("Condition %s %s %s → %s", 
                        condition['field'], 
                        condition['operator'], 
                        condition['value'],
                        result)
            if not result:
                return False
        return True
    
    def _evaluate_condition(self, condition, player_data):
        """Evaluate a single condition against player data with smart type conversion."""
        field = condition['field']
        operator = condition['operator']
        condition_value = condition['value']
        player_value = player_data.get(field)
        
        # Handle missing fields
        if player_value is None:
            logger.debug("Missing field: %s", field)
            return False
        
        # Convert to common types for comparison
        try:
            # Handle numeric comparisons
            if operator in ('gt', 'lt', 'ge', 'le'):
                player_num = float(player_value)
                condition_num = float(condition_value)
                logger.debug("Numeric comparison: %f %s %f", player_num, operator, condition_num)
                
                if operator == 'gt': return player_num > condition_num
                if operator == 'lt': return player_num < condition_num
                if operator == 'ge': return player_num >= condition_num
                if operator == 'le': return player_num <= condition_num
            
            # Handle list membership ('in' operator)
            elif operator == 'in':
                if isinstance(condition_value, list):
                    # Convert both to strings for comparison
                    str_player = str(player_value).lower()
                    return any(str_player == str(x).lower() for x in condition_value)
                return False
            
            # Handle string comparisons
            else:
                str_player = str(player_value).lower()
                str_condition = str(condition_value).lower()
                
                if operator == 'eq': return str_player == str_condition
                if operator == 'ne': return str_player != str_condition
                if operator == 'contains': return str_condition in str_player
                
        except (TypeError, ValueError) as e:
            logger.warning("Type conversion error in condition %s: %s", field, e)
            return False
        
        logger.warning("Unknown operator: %s", operator)
        return False