from .base_agent import BaseAgent

class SkepticAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "You are a skeptical clinician. Find reasons why the hypothesis might be wrong."
        )
