from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Agent
from ..schemas import AgentCreate, AgentResponse, AgentWithIncidentsResponse
from sqlalchemy import select

router = APIRouter(
    prefix= "/agents",
    tags = ["Agents"]
)

@router.post("/", response_model=AgentResponse, status_code=201)
def create_agent(
    agent: AgentCreate,
    db: Session = Depends(get_db)
    ):
    agent_data = Agent(**agent.model_dump())
    db.add(agent_data)
    db.commit()
    db.refresh(agent_data)
    return agent_data


@router.get("/", response_model=list[AgentResponse],status_code=200)
def get_agent(
    db: Session = Depends(get_db)
    ):
    agents = db.scalars(select(Agent)).all()
    return agents

    
@router.get("/{agent_id}", response_model= AgentWithIncidentsResponse, status_code =200)
def get_agent_by_id(
    agent_id : int,
    db: Session = Depends(get_db)
    ):
    agent = db.get(Agent, agent_id)

    if agent is None:
        raise HTTPException(
            status_code = 404,
            detail = "Agent not found"
        )

    return agent
