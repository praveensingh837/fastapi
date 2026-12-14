from .database import SessionLocal
from .models import Agent, Incident

db = SessionLocal()

try:
    incident_data = db.get(Incident,1)
    agent_data = db.get(Agent,1)
    print("*"*15)
    if incident_data is None:
        print("Incident not found")

    elif agent_data is None:
        print("Agent not found")
    else:
    
        print(f"incident_data: {incident_data.id}")
        print(f"agent_data: {agent_data.id}")
        print("*"*15)
        if incident_data and agent_data:
            incident_data.agent = agent_data
        db.commit()
        print(f"Assigned Agent ID: {incident_data.agent_id}")
        print(f"Assigned Agent Name: {incident_data.agent.name}")


finally:
    db.close()