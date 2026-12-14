from .database import SessionLocal
from .models import Incident, Agent

db = SessionLocal()

try:
    agent = db.get(Agent,1)
    if Agent is None:
        print("Agent not found")
    else:
        incident_data = Incident(
            title = "RF faulty",
            description = "radio frequency module faulty.",
            severity = 5,
            status= "OPEN"
        )
        incident_data.agent = agent
        db.add(incident_data)
        db.commit()
        db.refresh(incident_data)
        print(f"Incident id: {incident_data.id}")
        print(f"Incident title: {incident_data.title}")
        print(f"Incident agent name: {incident_data.agent.name}")
        print(f"Incident  agent_id: {incident_data.agent_id}")
finally:
    db.close()