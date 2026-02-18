from src.agents.neurology_agent import NeurologyAgent
from src.agents.cardiology_agent import CardiologyAgent
from src.agents.genetics_agent import GeneticsAgent
from src.agents.pediatrics_agent import PediatricsAgent
from src.agents.skeptic_agent import SkepticAgent
from src.rag.rag_store import query_knowledge

class Orchestrator:
    def __init__(self):
        self.neuro = NeurologyAgent()
        self.cardio = CardiologyAgent()
        self.genetics = GeneticsAgent()
        self.peds = PediatricsAgent()
        self.skeptic = SkepticAgent()
        self.state = []

    def reason(self, timeline):
        neurology = self.neuro.run(str(timeline))
        cardiology = self.cardio.run(str(timeline))
        genetics = self.genetics.run(str(timeline))
        pediatrics = self.peds.run(str(timeline))

        rag = query_knowledge("genetic syndrome seizures arrhythmia")

        skeptic = self.skeptic.run(
            f"""
            Neurology: {neurology}
            Cardiology: {cardiology}
            Genetics: {genetics}
            Pediatrics: {pediatrics}
            Evidence: {rag}
            """
        )

        self.state.append({
            "neurology": neurology,
            "cardiology": cardiology,
            "genetics": genetics,
            "pediatrics": pediatrics,
            "rag": rag["documents"],
            "skeptic": skeptic
        })

        return self.state
