from langchain_community.llms import Ollama

llm = Ollama(model="llama3:8b")

def extract_symptoms(text: str):
    prompt = f"""
Extract medical symptoms with age information.
Return JSON list with keys: age, symptom.

Text:
{text}
"""
    response = llm.invoke(prompt)
    return response
