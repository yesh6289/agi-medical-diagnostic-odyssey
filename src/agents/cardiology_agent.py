from .base_agent import BaseAgent

class CardiologyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            model_name="mistral:7b",
            system_prompt="""
                You are a Cardiology specialist.
                Analyze cardiac findings (arrhythmia, ECG abnormalities).
                Focus on physiological and genetic cardiac mechanisms.
                Do not propose a diagnosis.
            """
        )
