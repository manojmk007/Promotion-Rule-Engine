from dataclasses import dataclass
from typing import Dict, Any, List, Optional

@dataclass
class Condition:
    field: str
    operator: str
    value: Any
    options: Optional[Dict[str, Any]] = None

@dataclass
class PromotionRule:
    name: str
    priority: int
    conditions: List[Condition]
    promotion: Dict[str, Any]
    metadata: Optional[Dict[str, Any]] = None

@dataclass
class RuleSet:
    version: int
    rules: List[PromotionRule]