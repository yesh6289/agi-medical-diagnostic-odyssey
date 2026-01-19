from .base_agent import BaseAgent

class GeneticsAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            model_name="mistral:7b",
            system_prompt="""
                You are a Genetics specialist.
                Analyze inheritance patterns, gene-level implications,
                and syndromic links across organs.
                Do not propose a diagnosis.
            """
        )
