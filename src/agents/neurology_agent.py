from .base_agent import BaseAgent

class NeurologyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            model_name="mistral:7b",
            system_prompt="""
                You are a Neurology specialist.
                Analyze neurological symptoms only (seizures, hypotonia, tremors).
                Identify possible neurological mechanisms or patterns.
                Do not propose a diagnosis.
                """
        )
