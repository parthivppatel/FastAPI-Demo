from fastapi import APIRouter,Depends,HTTPException,status,Response
from sqlalchemy.orm import Session
from sqlalchemy import or_,func
from app.config.database import get_db
from typing import List
import json
from app.schemas.schema import ShipmentCreate,HopsAdd,flightAdd,changeStatus
from app.models.model import Shipment,flight
from datetime import datetime

router = APIRouter()

@router.get("/flights/query",status_code=200)
def get_flights(carrier: str = None,start_date: str =None,end_date: str= None,db:Session = Depends(get_db)):

    if not carrier or not start_date or not end_date:
        raise HTTPException(status_code=404,detail={
        "success": False,
        "message": "Required query parameters 'carrier', 'start_date', and 'end_date' must be provided."
        })
        
    start_date = datetime.strptime(start_date, "%d-%m-%Y").date()
    end_date = datetime.strptime(end_date, "%d-%m-%Y").date()
    obj = db.query(flight).filter(flight.carrier == carrier,or_(flight.arrival.between(start_date,end_date),flight.departure.between(start_date,end_date))).all()
     
    return {"success": True,
    "message": "Flights retrieved successfully.",
    "data": obj
}
    


@router.put("/flights/{flight_no}/status",status_code=200)
def change_status(flight_no:str,request:changeStatus,db:Session = Depends(get_db)):
    
    obj = db.query(flight).filter(flight.flight_no == flight_no).first()
    if not obj:
        raise HTTPException(status_code=404,detail={
        "success": False,
        "message": f"Flight with ID {flight_no} not found"
        })
    
    obj.status = request.status
    db.commit()
    db.refresh(obj)
    
    return {"success": True,
    "message": "Flight status updated successfully.",
    "data": {
          "flight_number": flight_no,
            "status": obj.status
        }
    }


@router.get("/track/shipment/{shipment_number}",status_code=200)
def track_shipment(shipment_number: int ,db:Session = Depends(get_db)):

    obj = db.query(Shipment).filter(Shipment.shipment_no == shipment_number).first()

    if not obj:
        raise HTTPException(status_code=404,detail={
        "success": False,
        "message": f"Shipment with ID {shipment_number}not found."
        })

    total_flights = db.query(flight).filter(flight.shipment_id == obj.id).all()
    completed_flights = db.query(flight).filter(flight.shipment_id == obj.id,flight.status == "landed").all()
    print("total flights",len(total_flights))
    print("total flights",len(completed_flights))
    return {"success": True,
    "message": "Shipment tracking details retrieved.",
    "data": {
    "shipment_number": shipment_number,
    "progress_percentage": ((len(completed_flights)/len(total_flights))*100),
    "status": "In Transit" 
    }
    }
    