from src.agents.cardiology_agent import CardiologyAgent

agent = CardiologyAgent()

result = agent.run(
    "Child with seizures and arrhythmia since age 6"
)

print(result)
