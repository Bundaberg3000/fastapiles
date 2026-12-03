
from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter(prefix="/customers", tags=["customers"])



#CUSTOMERS


class Customer(BaseModel):
    name: str = ""
    email: str = ""
    adres: str = ""


customers = {
    1: Customer(name="Jan de Vries", email="jan.devries@example.com", adres="Kerkstraat 12, 1017 GC Amsterdam"),
    2: Customer(name="Sanne Bakker", email="sanne.bakker@example.com", adres="Oudegracht 45, 3511 AB Utrecht"),
    3: Customer(name="Mohamed El Amrani", email="m.elamrani@example.com", adres="Coolsingel 88, 3012 AG Rotterdam"),
    4: Customer(name="Lotte Jansen", email="lotte.jansen@example.com", adres="Grote Markt 3, 9711 LV Groningen"),
    5: Customer(name="Daan Visser", email="daan.visser@example.com", adres="Stratumseind 21, 5611 ET Eindhoven"),
}

@router.get("/")
def show_customers():
    return customers

@router.get("/{customer_id}")
def show_customer(customer_id: int):
    if customer_id not in customers:
        return {"error": "Customer not found"}
    return customers[customer_id]

@router.post("/{customer_id}")
def add_customer(customer_id: int, customer: Customer):
    customers[customer_id] = customer
    return {"Message":"Customer added"}

@router.put("/{customer_id}")
def update_customer(customer_id: int, customer: Customer):
    if customer_id not in customers:
        return {"error": "Customer not found"}
    customers[customer_id]= customer
    return {"Message": "Customer updated"}

@router.delete("/{customer_id}")
def remove_customer(customer_id: int):
    if customer_id not in customers:
        return {"error": "Customer not found"}
    del customers[customer_id]
    return {"Message": "Customer removed"}
