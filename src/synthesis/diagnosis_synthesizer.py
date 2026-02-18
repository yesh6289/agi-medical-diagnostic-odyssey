from src.utils.cloud_ollama_llm import CloudOllamaLLM

llm = CloudOllamaLLM()

def synthesize(reasoning_state):
    prompt = f"""
        You are an attending physician coordinating a multi-specialty
        AI medical board.

        TASK:
        Review the aggregated specialist analyses below and produce
        a ranked list of possible diagnostic hypotheses.

        GUIDELINES:
        - Integrate insights across all specialties.
        - Highlight key evidence supporting each hypothesis.
        - Note uncertainties or conflicting findings.
        - Do NOT present conclusions as definitive diagnoses.
        - Keep reasoning concise and clinically grounded.

        MULTI-AGENT ANALYSIS:
        {reasoning_state}

        OUTPUT:
        Provide a ranked list of possible conditions with brief reasoning.
    """
    return llm.generate(prompt)
