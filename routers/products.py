from fastapi import APIRouter, HTTPException
from schemas import Product
import storage
import repository

router = APIRouter(
    prefix="/products",
    tags=["products"],
)

@router.get("/")
def get_products(limit: int = 10):
    return repository.get_all_products(limit)

@router.get("/{product_id}")
def get_product(product_id: int):
    product = repository.get_product(product_id)
    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return product

@router.post("/", status_code=201)
def create_product(product: Product):
    return repository.create_product(product)

@router.delete("/{product_id}")
def delete_product(product_id: int):
    product = repository.delete_product(product_id)

    if not product:
        raise HTTPException(
            status_code=404, 
            detail="Product not found"
            )
    return product

@router.put("/{product_id}")
def update_product(product_id: int, product: Product):
    updated_product = repository.update_product(product_id, product)

    if not updated_product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return updated_product