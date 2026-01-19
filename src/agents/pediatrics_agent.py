from .base_agent import BaseAgent

class PediatricsAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            model_name="mistral:7b",
            system_prompt="""
                You are a Pediatrician.
                Analyze symptoms in the context of child development,
                growth milestones, and age-related presentation.
                Do not propose a diagnosis.
            """
        )
