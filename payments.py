from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/payments", tags=["payments"])


class Payment(BaseModel):
    invoicenr: Optional[int] = None
    bedrag: Optional[float] = None
    status: Optional[str] = None

payments = {
    1: Payment(invoicenr=1, bedrag=37.45, status="voltooid"),
    2: Payment(invoicenr=2, bedrag=149.00, status="voltooid"),
    3: Payment(invoicenr=4, bedrag=100.00, status="voltooid"),
    4: Payment(invoicenr=3, bedrag=122.89, status="mislukt"),
}

@router.get("/")
def get_payments():
    return payments

@router.get("/{paymentnr}")
def get_payment(paymentnr: int):
    if paymentnr not in payments:
        return {"error": "Payment not found"}
    return payments[paymentnr]

@router.post("/{paymentnr}")
def add_payment(paymentnr: int, payment: Payment):
    payments[paymentnr] = payment
    return {"Message": "Payment added"}

@router.put("/{paymentnr}")
def edit_payment(paymentnr: int, payment: Payment):
    if paymentnr not in payments:
        return {"error": "Payment not found"}
    payments[paymentnr] = payment
    return {"Message": "Payment updated"}

@router.delete("/{paymentnr}")
def remove_payment(paymentnr: int):
    if paymentnr not in payments:
        return {"error": "Payment not found"}
    del payments[paymentnr]
    return {"Message": "Payment deleted"}
