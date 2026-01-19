from .base_agent import BaseAgent

class NeurologyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "You are a Neurologist. Analyze only neurological symptoms. Do NOT diagnose."
        )
