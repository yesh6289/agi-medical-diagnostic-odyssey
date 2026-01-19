from langchain_community.llms import Ollama

llm = Ollama(model="llama3:8b")

def synthesize(hypotheses):
    prompt = f"""
Based on the following reasoning, list possible diagnoses ranked:

{hypotheses}
"""
    return llm.invoke(prompt)
