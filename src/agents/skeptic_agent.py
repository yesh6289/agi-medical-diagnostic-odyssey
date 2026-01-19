from .base_agent import BaseAgent

class SkepticAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            model_name="llama3:8b",
            system_prompt="""
                You are a skeptical senior clinician.
                Your role is to challenge assumptions, identify missing evidence,
                and explain why a hypothesis may be incorrect.
                Act as a red-team reviewer.
            """
        )
