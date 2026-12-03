from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter(prefix="/invoices", tags=["invoices"])


class Invoice(BaseModel):
    date: str = ""
    bedrag: Optional[float] = None
    status: str = ""
    klantnr: Optional[int] = None
    ordernr: Optional[int] = None

invoices = {
    1: Invoice(date="2026-11-02", bedrag=37.45, status="betaald", klantnr=1, ordernr=1),
    2: Invoice(date="2026-11-05", bedrag=149.00, status="betaald", klantnr=2, ordernr=2),
    3: Invoice(date="2026-11-12", bedrag=122.89, status="open", klantnr=3, ordernr=3),
    4: Invoice(date="2026-11-20", bedrag=249.00, status="gedeeltelijk betaald", klantnr=4, ordernr=4),
    5: Invoice(date="2026-11-28", bedrag=45.89, status="open", klantnr=1, ordernr=5),
}

@router.get("/")
def get_invoices():
    return invoices

@router.get("/{invoicenr}")
def get_invoice(invoicenr: int):
    if invoicenr not in invoices:
        return {"error": "Invoice not found"}
    return invoices[invoicenr]


@router.post("/{invoicenr}")
def add_invoice(invoicenr: int, invoice: Invoice):
    invoices[invoicenr] = invoice
    return {"Message": "Invoice added"}

@router.put("/{invoicenr}")
def edit_invoice(invoicenr: int, invoice: Invoice):
    if invoicenr not in invoices:
        return {"error": "Invoice not found"}
    invoices[invoicenr]= invoice
    return {"Message": "Invoice updated"}

@router.delete("/{invoicenr}")
def remove_invoice(invoicenr: int):
    if invoicenr not in invoices:
        return {"error": "Invoice not found"}
    del invoices[invoicenr]
    return {"Message": "Invoice deleted"}
