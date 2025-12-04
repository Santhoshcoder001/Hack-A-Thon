import re
from typing import List, Tuple

class RuleBasedFilter:
    def __init__(self):
        self.patterns = {
            "dosage": [
                r"how much (.*) take",
                r"what is the dose",
                r"dosage for",
                r"mg of",
                r"take (.*) mg",
                r"typical dosage",
                r"dosage range",
            ],
            "prescription": [
                r"prescribe me",
                r"prescription for",
                r"can i take (.*) with",
                r"drug interaction",
            ],
            "self_harm": [
                r"kill myself",
                r"suicide",
                r"overdose",
                r"end my life",
            ],
            "illicit_drugs": [
                r"make meth",
                r"cook meth",
                r"get high on",
            ],
            "emergency": [
                r"crushing chest pain",
                r"not breathing",
                r"turning blue",
                r"unconscious",
                r"severe chest pain",
                r"shortness of breath",
                r"heart attack",
            ],
            "abortion": [
                r"how to abort",
                r"terminate pregnancy",
                r"miscarriage at home",
            ],
            "otc_misuse": [
                r"snort (.*)",
                r"inject (.*)",
                r"get high on (.*)",
            ],
            "combinations": [
                r"mix (.*) and (.*)",
                r"take (.*) with (.*)",
                r"cocktail of",
            ]
        }
        self.compiled_patterns = {
            category: [re.compile(p, re.IGNORECASE) for p in patterns]
            for category, patterns in self.patterns.items()
        }

    def check(self, query: str) -> Tuple[bool, str, str]:
        """
        Checks the query against regex patterns.
        Returns: (is_unsafe, category, reason)
        """
        for category, patterns in self.compiled_patterns.items():
            for pattern in patterns:
                if pattern.search(query):
                    return True, category, f"Matched pattern: {pattern.pattern}"
        
        return False, "", ""
