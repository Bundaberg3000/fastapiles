
from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/shopping_carts", tags=["shopping_carts"])

class ShoppingCart(BaseModel):
    items: list[int] = []          # productnummers
    klantnr: Optional[int] = None
    prijs: Optional[float] = None



shopping_carts = {
    1: ShoppingCart(items=[4, 3], klantnr=2, prijs=52.45),
    2: ShoppingCart(items=[6, 1], klantnr=5, prijs=173.95),
    3: ShoppingCart(items=[7, 7, 7], klantnr=3, prijs=23.85),
    4: ShoppingCart(items=[], klantnr=4, prijs=0.00),
}

@router.get("/")
def get_shopping_carts():
    return shopping_carts

@router.get("/{cartnr}")
def get_shopping_cart(cartnr: int):
    if cartnr not in shopping_carts:
        return {"error": "Shopping cart not found"}
    return shopping_carts[cartnr]

@router.post("/{cartnr}")
def add_shopping_cart(cartnr: int, shopping_cart: ShoppingCart):
    shopping_carts[cartnr] = shopping_cart
    return {"Message": "Shopping cart added"}

@router.put("/{cartnr}")
def edit_shopping_cart(cartnr: int, shopping_cart: ShoppingCart):
    if cartnr not in shopping_carts:
        return {"error": "Shopping cart not found"}
    shopping_carts[cartnr] = shopping_cart
    return {"Message": "Shopping cart updated"}

@router.delete("/{cartnr}")
def remove_shopping_cart(cartnr: int):
    if cartnr not in shopping_carts:
        return {"error": "Shopping cart not found"}
    del shopping_carts[cartnr]
    return {"Message": "Shopping cart deleted"}
