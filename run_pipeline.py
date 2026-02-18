from src.ingestion.parse_notes import extract_symptoms
from src.timeline.build_timeline import build_timeline
from src.orchestrator.orchestrator import Orchestrator
from src.react_loop.react_loop import react_loop
from src.synthesis.diagnosis_synthesizer import synthesize
from src.output.report_generator import generate_report

class run_pipeline:
    
    def __init__(self, user_input):
        self.data = user_input
    
    def execute(self):
        with open("data/raw/patient_notes.txt") as f:
            text = f.read()
        
        raw = extract_symptoms(self.data)
        timeline = build_timeline(raw)

        orch = Orchestrator()
        reasoning = react_loop(orch, timeline)

        final = synthesize(reasoning)
        generate_report(final)

        print("Pipeline completed. Check diagnostic_report.md")
        return final
