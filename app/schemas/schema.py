from pydantic import BaseModel
from typing import Optional,List
from app.models.model import flight,Shipment
from fastapi import HTTPException
class ShipmentCreate(BaseModel):
    origin : str
    destination : str
    shipment_number : int
    # try:
    #     obj = Shipment(origin = origin,destination = destination,shipment_no = shipment_number)
    # except Exception as e:
    #     raise HTTPException(status_code=400,detail={
    #     "success": False,
    #     "message": "Origin and destination are required fields."
    #     })

class HopsAdd(BaseModel):
    previous_hop : str
    next_hop : str
    new_hop : str

class flightAdd(BaseModel):    
  carrier : str
  from_ : str
  to : str
  flight_number : str
  departure : str
  arrival : str

class changeStatus(BaseModel):
   status:str

 