from .database import SessionLocal
from .models import Agent, Incident

db = SessionLocal()

try:
    agent = db.get(Agent,1)
    if agent is None:
        print("Agent not found")
    print(agent.incidents)        
    for incident in agent.incidents:
        print(f"id: {incident.id}")
        print(f"title: {incident.title}")
        print(f"status: {incident.status}")

finally:
    db.close()