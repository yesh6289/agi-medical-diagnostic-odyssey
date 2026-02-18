from src.utils.cloud_ollama_llm import CloudOllamaLLM

llm = CloudOllamaLLM()

def extract_symptoms(text: str):
    prompt = f"""
    Extract medical symptoms from the text along with any
    associated age, time reference, or clinical timeline.

    RULES:
    - Identify only medical symptoms or clinical findings.
    - Include age, year, or time reference if mentioned.
    - If age is unclear, use "unknown".
    - Avoid assumptions or hallucinated symptoms.
    - Keep wording concise.

    OUTPUT FORMAT:
    Return a JSON list where each item has:
    - "age"
    - "symptom"

    TEXT:
    {text}

    JSON OUTPUT ONLY:
    """

    response = llm.generate(prompt)
    return response
