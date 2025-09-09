from fastapi import APIRouter,Depends,HTTPException,status,Response
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.config.database import get_db
from typing import List
import json
from app.schemas.schema import ShipmentCreate,HopsAdd,flightAdd,changeStatus
from app.models.model import Shipment,flight
from datetime import datetime

router = APIRouter(prefix="/shipments")


@router.post("/create",status_code=201)
def create_shipment(ship:ShipmentCreate,db:Session = Depends(get_db)):
    hops = []
    hops.append(ship.origin)
    hops.append(ship.destination)
    json_str = json.dumps(hops)
    obj = Shipment(origin = ship.origin,destination = ship.destination,shipment_no = ship.shipment_number,hops= json_str)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    
    return {"success": True,
    "message": "Shipment created successfully.",
    "data": {
    "shipment_number": obj.shipment_no,
    "hops": json.loads(obj.hops)
    }
}

@router.post("/{shipment_number}/hops/add/",status_code=201)
def add_hops(shipment_number:int,hops:HopsAdd,db:Session = Depends(get_db)):

    obj = db.query(Shipment).filter(Shipment.shipment_no == shipment_number).first()
    if not obj:
        raise HTTPException(status_code=404,detail={
        "success": False,
        "message": "Shipment with ID not found."
        })
    json_arr = json.loads(obj.hops)
    for i,val in enumerate(json_arr):
        if val == hops.previous_hop:
            json_arr.insert(i+1,hops.new_hop)
            break
    obj.hops = json.dumps(json_arr)
    db.commit()
    db.refresh(obj)
    
    return {"success": True,
    "message": "Hop added successfully.",
    "data": {
    "shipment_number": obj.shipment_no,
    "hops": json.loads(obj.hops)
    }
}
    

@router.post("/{shipment_number}/flights/add/",status_code=201)
def add_flights(shipment_number:int,request:flightAdd,db:Session = Depends(get_db)):
    
    obj = db.query(Shipment).filter(Shipment.shipment_no == shipment_number).first()
    if not obj:
        raise HTTPException(status_code=404,detail={
        "success": False,
        "message": f"Shipment with ID {shipment_number} not found."
        })
    
    if not obj.origin == request.from_ and not obj.destination == request.to:
        raise HTTPException(status_code=404,detail={
            "success": False,
            "message": "Unable to add a flight. The 'from' and 'to' locations are not consecutive hops for this shipment."
        })
    
    flight_obj = flight(
        status = "in-transit",
        carrier = request.carrier,
        from_ = request.from_,
        to_ = request.to,
        flight_no = request.flight_number,
        departure = datetime.strptime(request.departure, '%Y-%m-%d').date(),
        arrival = datetime.strptime(request.arrival, '%Y-%m-%d').date(),
        shipment_id = obj.id
        )
    db.add(flight_obj)
    db.commit()
    db.refresh(flight_obj)
    
    return {"success": True,
    "message": "Flight information added successfully.",
    "data": flight_obj
    }



@router.get("/{shipment_number}/hops",status_code=200)
def get_hops(shipment_number:int,db:Session = Depends(get_db)):

    obj = db.query(Shipment).filter(Shipment.shipment_no == shipment_number).first()
    if not obj:
        raise HTTPException(status_code=404,detail={
        "success": False,
        "message": f"Shipment with ID {shipment_number} not found."
        })
    
    return {"success": True,
    "message": "Hops retrieved successfully.",
    "data": {
    "shipment_number": obj.shipment_no,
    "hops": json.loads(obj.hops)
    }
}
    

