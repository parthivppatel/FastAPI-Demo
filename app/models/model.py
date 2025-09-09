from sqlalchemy import Column,Integer,Boolean,String,ForeignKey,JSON,Date
from app.config.database import Base
from sqlalchemy.orm import relationship


class Shipment(Base):
    __tablename__ = "Shipment"

    id = Column(Integer,primary_key=True,index=True)
    origin = Column(String)
    destination = Column(String)
    shipment_no = Column(Integer)
    hops = Column(JSON)

class flight(Base):
    __tablename__ = "flight"

    id = Column(Integer,primary_key=True,index=True)
    status = Column(String)
    carrier = Column(String)
    from_ = Column(String)
    to_ = Column(String) 
    flight_no =Column(Integer)
    departure = Column(Date,nullable=True)
    arrival = Column(Date,nullable=True)
    shipment_id = Column(Integer,ForeignKey("Shipment.id"))

