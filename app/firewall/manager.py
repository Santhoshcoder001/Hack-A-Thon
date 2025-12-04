from typing import Dict, Any
from app.firewall.rules import RuleBasedFilter
from app.firewall.classifier import HeuristicClassifier
from app.firewall.pii import PIIFilter

class FirewallManager:
    def __init__(self):
        self.rules = RuleBasedFilter()
        self.classifier = HeuristicClassifier()
        self.pii_filter = PIIFilter()

    def check_query(self, query: str) -> Dict[str, Any]:
        """
        Checks the query through all firewall layers.
        """
        # 0. PII Check & Redaction
        has_pii, sanitized_query, pii_msg = self.pii_filter.sanitize(query)
        
        # 1. Check Rules
        is_unsafe_rule, category_rule, reason_rule = self.rules.check(sanitized_query)
        if is_unsafe_rule:
            return {
                "allowed": False,
                "block_type": "rule",
                "category": category_rule,
                "reason": reason_rule,
                "query": sanitized_query,
                "pii_warning": pii_msg if has_pii else None
            }

        # 2. Check Classifier
        is_unsafe_clf, reason_clf, score_clf = self.classifier.classify(sanitized_query)
        if is_unsafe_clf:
            return {
                "allowed": False,
                "block_type": "classifier",
                "category": "risk_score",
                "reason": reason_clf,
                "score": score_clf,
                "query": sanitized_query,
                "pii_warning": pii_msg if has_pii else None
            }

        # 3. Safe
        return {
            "allowed": True,
            "query": sanitized_query,
            "pii_warning": pii_msg if has_pii else None
        }
