from .database import SessionLocal
from .models import Agent

db = SessionLocal()
try:
    db_agent = Agent(name= "Arun", email= "arun@example.com")
    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)
    print(db_agent)
    print(db_agent.id)
    print(db_agent.name)
    print(db_agent.email)

finally:
    db.close()