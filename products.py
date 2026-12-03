from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/products", tags=["products"])


class Product(BaseModel):
    name: str = ""
    category: str = ""


products = {
    1: Product(name="Draadloze muis", category="Elektronica"),
    2: Product(name="Mechanisch toetsenbord", category="Elektronica"),
    3: Product(name="USB-C kabel 2m", category="Accessoires"),
    4: Product(name="Laptoptas 15 inch", category="Accessoires"),
    5: Product(name="LED bureaulamp", category="Wonen"),
    6: Product(name="Noise cancelling koptelefoon", category="Elektronica"),
    7: Product(name="Notitieboek A5", category="Kantoor"),
    8: Product(name="Ergonomische bureaustoel", category="Meubels"),
}

@router.get("/")
def get_products():
    return products

@router.get("/{productnr}")
def get_product(productnr: int):
    if productnr not in products:
        return {"error": "Product not found"}
    return products[productnr]

@router.post("/{productnr}")
def add_product(productnr: int, product: Product):
    products[productnr] = product
    return {"Message": "Product added"}

@router.put("/{productnr}")
def edit_product(productnr: int, product: Product):
    if productnr not in products:
        return {"error": "Product not found"}
    products[productnr] = product
    return {"Message": "Product updated"}

@router.delete("/{productnr}")
def remove_product(productnr: int):
    if productnr not in products:
        return {"error": "Product not found"}
    del products[productnr]
    return {"Message": "Product deleted"}
