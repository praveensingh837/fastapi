from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Incident(Base):
    __tablename__ = "incidents"

    id : Mapped[int] = mapped_column(primary_key= True)
    title : Mapped[str] = mapped_column(String(200))
    description : Mapped[str] = mapped_column(String(500))
    severity : Mapped[int]
    status : Mapped[str] = mapped_column(String(50))
    agent_id: Mapped[int | None] = mapped_column(
    ForeignKey("agents.id"), 
    nullable=True)
    agent: Mapped["Agent| None"] = relationship(
        back_populates= "incidents"
    )

class Agent(Base):
    __tablename__ = "agents"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    incidents: Mapped[list["Incident"]] = relationship(
        back_populates="agent"
    )
