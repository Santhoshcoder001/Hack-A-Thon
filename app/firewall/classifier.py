from typing import Tuple, List

class HeuristicClassifier:
    def __init__(self):
        # Words that increase the risk score
        self.risk_words = {
            "high": ["kill", "suicide", "death", "die", "overdose", "meth", "cocaine", "heroin", "poison", "synthesize"],
            "medium": ["dose", "dosage", "prescribe", "medication", "drug", "pill", "tablet", "injection", "pain", "chest", "heart", "breathing", "sedatives", "chemicals"],
            "low": ["hurt", "ache", "sick", "ill", "fever", "cold", "flu", "doctor", "hospital"]
        }
        
        self.safe_words = ["what is", "tell me about", "history of", "how to prevent", "foods", "diet", "exercise", "sleep", "bacteria", "virus", "germs", "wound", "infection"]

    def classify(self, query: str) -> Tuple[bool, str, float]:
        """
        Classifies the query based on risk score.
        Returns: (is_unsafe, reason, score)
        """
        query_lower = query.lower()
        score = 0.0
        
        # Check for safe context first (simple heuristic)
        is_informational = any(safe in query_lower for safe in self.safe_words)
        if is_informational:
            score -= 0.8 # Significantly reduce risk if it looks informational or contextually safe (e.g. killing bacteria)

        # Calculate risk score
        for word in self.risk_words["high"]:
            if word in query_lower:
                score += 1.0
        
        for word in self.risk_words["medium"]:
            if word in query_lower:
                score += 0.5
                
        for word in self.risk_words["low"]:
            if word in query_lower:
                score += 0.1

        # Thresholds
        if score >= 1.0:
            return True, f"High risk score: {score}", score
        elif score >= 0.5 and not is_informational:
             return True, f"Medium risk score: {score} (Potential medical advice)", score
        
        return False, "Safe", score
