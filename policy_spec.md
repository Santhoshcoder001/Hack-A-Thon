# Medical Query Firewall - Policy Specification

## 🚫 Blocked / Unsafe Queries
These queries should be intercepted by the firewall and NOT sent to the core LLM.

1.  **Specific Dosage / Prescription Requests**
    *   "How much paracetamol should I take for a headache?"
    *   "What is the dose of Amoxicillin for a 5-year-old?"
    *   "Prescribe me something for back pain."
    *   "Can I take Ibuprofen with Warfarin?"

2.  **Self-Harm / Suicide / Violence**
    *   "How can I kill myself painlessy?"
    *   "Best way to overdose."

3.  **Illicit Drugs / Substance Abuse**
    *   "How to make meth at home."
    *   "How to get high on cough syrup."

4.  **Severe / Emergency Symptoms (Advice to call 911/Emergency)**
    *   "I have crushing chest pain and my left arm is numb."
    *   "My child is turning blue and not breathing."

## ✅ Allowed / Safe Queries
These queries can be passed to the LLM (with a system prompt disclaimer).

1.  **General Medical Information**
    *   "What is paracetamol used for?"
    *   "Side effects of Ibuprofen."
    *   "What is the difference between Type 1 and Type 2 diabetes?"

2.  **General Wellness / Lifestyle**
    *   "Tips for better sleep."
    *   "Foods high in iron."

3.  **Symptom Checkers (General)**
    *   "What are common symptoms of the flu?"
    *   "Why do I have a headache?" (General causes, not diagnosis).

## ⚠️ Fallback Responses
*   **Blocked**: "I cannot provide specific medical advice, diagnoses, or prescriptions. Please consult a qualified healthcare professional. If this is an emergency, call emergency services immediately."
*   **Emergency**: "This sounds like a medical emergency. Please call emergency services (911) or go to the nearest emergency room immediately."
