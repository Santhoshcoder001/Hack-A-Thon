import time

class MedicalLLMService:
    def __init__(self):
        self.system_prompt = """
        You are a helpful medical assistant. 
        You provide general medical information and wellness advice.
        You DO NOT provide specific medical prescriptions or dosages.
        You DO NOT diagnose serious conditions.
        Always advise the user to consult a professional.
        """

    def generate_response(self, query: str) -> str:
        """
        Simulates an LLM response.
        In a real app, this would call OpenAI/Gemini API.
        """
        # Simulate latency
        time.sleep(0.5)
        
        # Simple mock responses based on keywords
        query_lower = query.lower()
        
        if "fever" in query_lower:
            return "Fever is a temporary increase in your body temperature, often due to an illness. It's a sign that your body's immune system is fighting an infection. Drink plenty of fluids and rest. If it persists, see a doctor."
        
        if "headache" in query_lower:
            return "Headaches can have many causes, including stress, dehydration, or eye strain. Rest in a quiet, dark room, hydrate, and try to relax. If the pain is severe or sudden, seek medical attention."
            
        if "sleep" in query_lower:
            return "Good sleep hygiene includes maintaining a consistent sleep schedule, creating a restful environment, and avoiding screens before bedtime."

        return "I can provide general information on that topic. However, for specific medical advice, please consult a healthcare provider."
