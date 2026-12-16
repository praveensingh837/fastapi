from sqlalchemy import select, or_, and_

from .database import SessionLocal
from .models import Incident, Agent


db = SessionLocal()

try:
    print("*"*15)
    print("*"*5,"INNER JOIN","*"*5)
    stmt = select(Incident.title, Agent.name).join(Agent)
    join_incident_data = db.execute(stmt).all()
    # join_incident_data1 = db.scalars(stmt).all()
    print(f"join_incident_data: {join_incident_data}")
    for data in join_incident_data:
        print(f"Title :{data.title}")
        print(f"Agent Name: {data.name}")
        print("*" * 15)
    # print(f"join_incident_data1:{join_incident_data1}")
    # for data in join_incident_data1:
    #     print("@" * 15)
    #     print(f"Title :{data}")
    #     print("@" * 15)
    print("*"*5,"LEFT JOIN","*"*5)
    stmt_left_join = select(Incident.title, Agent.name).outerjoin(Agent)
    left_join_incident_data = db.execute(stmt_left_join).all()
    print(f"left_join_incident_data: {left_join_incident_data}")
    for data in left_join_incident_data:
        print(f"Title: {data.title}")
        print(f"Agent Name: {data.name}")
        print("*" * 15)
    
    print("*"*35)
    print("*"*5,"Explicit JOIN Statement","*"*5)
    print("*"*35)
    stmt_explicit = select(Incident.title, Agent.name).join(Agent, Incident.agent_id == Agent.id)
    explicit_join_data = db.execute(stmt_explicit).all()
    for incident in explicit_join_data:
        print(f"Title_explicit:{incident.title}")
        print(f"Name_explicit:{incident.name}")
        print("*" * 15)

    #join with filter agent name
    print("*"*40)
    print("*"*5,"join with filter agent name","*"*5)
    print("*"*40)
    stmt_agent_name = select(Incident.id, Incident.title, Agent.name).join(Agent).where(Agent.name == "Arun")
    db_join_data = db.execute(stmt_agent_name).all()
    for incident in db_join_data:
        print(f"{incident.id}. Title: {incident.title}. Agent_name: {incident.name}.")

    # And
    print("*"*30)
    print("*"*5,"And Conditions","*"*5)
    print("*"*30)
    stmt_and = select(Incident.id,Incident.title,Incident.severity,Agent.name).join(Agent, Incident.agent_id == Agent.id).where(Agent.name== "Rahul", Incident.severity >= 4)
    db_output_and = db.execute(stmt_and).all()
    print(db_output_and)
    for data in db_output_and:
        print(f"Id:{data.id}. | Title:{data.title}. | Severity:{data.severity}. | Agent Name: {data.name}.")


    print("*"*30)
    print("*"*5,"or Conditions","*"*5)
    print("*"*30)
    stmt_or = select(Incident.id, Incident.title, Incident.severity, Agent.name).join(Agent).where(or_(Agent.name =="Rahul", Incident.severity >= 5))
    or_db_output = db.execute(stmt_or).all()
    for data in or_db_output:
        print(f"Id:{data.id}. | Title:{data.title}. | Severity:{data.severity}. | Agent Name: {data.name}.")

    print("*"*30)
    print("*"*5,"and both or Conditions","*"*5)
    print("*"*30)
    stmt_and_or = select(Incident.id,Incident.title,Incident.severity,Agent.name).join(Agent).where(and_(or_(Agent.name=="Arun", Agent.name=="Rahul"), Incident.severity >= 4))
    output_and_or = db.execute(stmt_and_or).all()
    for data in output_and_or:
            print(f"Id:{data.id}. | Title:{data.title}. | Severity:{data.severity}. | Agent Name: {data.name}.")


    # in_ and or_ will produce the same result 
    print("*"*30)
    print("*"*5,"and both in Conditions","*"*5)
    print("*"*30)
    stmt_and_in = select(Incident.id,Incident.title,Incident.severity,Agent.name).join(Agent).where(Agent.name.in_(["Arun", "Rahul"]), Incident.severity >= 4)
    output_and_in = db.execute(stmt_and_in).all()
    for data in output_and_in:
            print(f"Id:{data.id}. | Title:{data.title}. | Severity:{data.severity}. | Agent Name: {data.name}.")
    

finally:
    db.close()