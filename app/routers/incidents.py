from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Incident, Agent
from ..schemas import IncidentCreate, IncidentResponse, IncidentUpdate
from sqlalchemy import select

router = APIRouter(
    prefix="/incidents",
    tags = ["Incidents"]
)

@router.post("/", response_model=IncidentResponse, status_code=201)
def create_incident(
        incident: IncidentCreate ,
        db: Session = Depends(get_db)
    ):
    db_incident = Incident(**incident.model_dump(exclude={"agent_id"}))

    if incident.agent_id is not None:
        agent_data = db.get(Agent, incident.agent_id) 
        if agent_data is None:
            raise HTTPException(
                status_code=404,
                detail= "Agent not found"
            )
        db_incident.agent = agent_data
        
    db.add(db_incident)
    db.commit()
    db.refresh(db_incident)
    return db_incident

@router.get("/", response_model=list[IncidentResponse], status_code=200 )
def get_incident(db: Session = Depends(get_db)):
    incidents = db.scalars(select(Incident)).all()
    return incidents


@router.get("/{incident_id}", response_model=IncidentResponse, status_code =200)
def get_incident(
    incident_id : int,
    db : Session = Depends(get_db)):
    incident = db.get(Incident, incident_id)
    print(f"incident:{incident}")
    if incident is None:
        raise HTTPException(
            status_code= 404,
            detail= "Incident not found"
        )
    return incident

@router.patch("/{incident_id}", response_model=IncidentResponse,status_code=200)
def update_incident(
    incident_id : int,
    incident : IncidentUpdate,
    db : Session = Depends(get_db)):
    db_incident = db.get(Incident, incident_id )
    if db_incident is None:
        raise HTTPException(
            status_code = 404,
            detail = "Incident not found."
        )
    update_data = incident.model_dump(exclude_unset=True, exclude_none=True)
    print("*"*15)
    print(f"update_data:{update_data}")
    print("*"*15)
    for field, value in update_data.items():
        setattr(db_incident,field, value)
    db.commit()
    db.refresh(db_incident)
    return db_incident


@router.delete("/{incident_id}", status_code=200)
def delete_incident(
    incident_id: int,
    db : Session = Depends(get_db)):
    db_incident = db.get(Incident, incident_id)
    if db_incident is None:
        raise HTTPException(
            status_code = 404,
            detail = "Incidnet not found."
        )
    print("*"*15)
    print(f"db_incident:{db_incident}")
    print("*"*15)
    db.delete(db_incident)
    db.commit()
    return f"Incident id: {incident_id} deleted successfully"
