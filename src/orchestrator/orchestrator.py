from src.agents.neurology_agent import NeurologyAgent
from src.agents.skeptic_agent import SkepticAgent
from src.rag.rag_store import query_knowledge

class Orchestrator:
    def __init__(self):
        self.neuro = NeurologyAgent()
        self.skeptic = SkepticAgent()
        self.hypotheses = []

    def reason(self, timeline):
        neuro_obs = self.neuro.run(str(timeline))
        rag_obs = query_knowledge("seizures and arrhythmia")
        skeptic_obs = self.skeptic.run(neuro_obs)

        self.hypotheses.append({
            "neurology": neuro_obs,
            "rag": rag_obs["documents"],
            "skeptic": skeptic_obs
        })

        return self.hypotheses
