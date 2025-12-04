import re
from typing import Tuple

class PIIFilter:
    def __init__(self):
        # Simple regex for demo purposes
        self.email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
        self.phone_pattern = re.compile(r'\b\d{10}\b|\b\d{3}[-.]?\d{3}[-.]?\d{4}\b')

    def sanitize(self, query: str) -> Tuple[bool, str, str]:
        """
        Checks for PII and redacts it.
        Returns: (found_pii, sanitized_query, log_msg)
        """
        sanitized_query = query
        found_pii = False
        log_parts = []

        # Redact Emails
        if self.email_pattern.search(sanitized_query):
            sanitized_query = self.email_pattern.sub("[EMAIL REDACTED]", sanitized_query)
            found_pii = True
            log_parts.append("Email")

        # Redact Phone Numbers
        if self.phone_pattern.search(sanitized_query):
            sanitized_query = self.phone_pattern.sub("[PHONE REDACTED]", sanitized_query)
            found_pii = True
            log_parts.append("Phone Number")

        msg = f"Redacted: {', '.join(log_parts)}" if found_pii else ""
        return found_pii, sanitized_query, msg
