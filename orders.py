from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/orders", tags=["orders"])


class Order(BaseModel):
    klantnr: Optional[int] = None
    items: list[int] = []          # productnummers
    prijs: Optional[float] = None


orders = {
    1: Order(klantnr=1, items=[1, 3], prijs=37.45),
    2: Order(klantnr=2, items=[6], prijs=149.00),
    3: Order(klantnr=3, items=[2, 1, 7], prijs=122.89),
    4: Order(klantnr=4, items=[8], prijs=249.00),
    5: Order(klantnr=1, items=[5, 7, 7], prijs=45.89),
}

@router.get("/")
def get_orders():
    return orders

@router.get("/{ordernr}")
def get_order(ordernr: int):
    if ordernr not in orders:
        return {"error": "Order not found"}
    return orders[ordernr]


@router.post("/{ordernr}")
def add_order(ordernr: int, order: Order):
    orders[ordernr] = order
    return {"Message": "Order added"}

@router.put("/{ordernr}")
def edit_order(ordernr: int, order: Order):
    if ordernr not in orders:
        return {"error": "Order not found"}
    orders[ordernr]= order
    return {"Message": "Order updated"}

@router.delete("/{ordernr}")
def remove_order(ordernr: int):
    if ordernr not in orders:
        return {"error": "Order not found"}
    del orders[ordernr]
    return {"Message": "Order deleted"}
