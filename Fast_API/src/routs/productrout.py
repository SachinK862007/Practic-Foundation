from fastapi import APIRouter, HTTPException
from src.utils.utils import get_all_products, create_products
from src.DTOs.productschema import CreateProduct

productRout = APIRouter()


@productRout.get("/")
def getAllProducts(product_id:int = None):
    allproducts = get_all_products()

    if not product_id:
        return allproducts

    
    for product in allproducts:
        if product["id"] == product_id:
            return product

    return HTTPException(status_code = 400, 
                        detail = {"error" : "Product not found fo this product"})



@productRout.get("/{id}")
def getOneProducts(id:int):
    #print(id)

    allproducts = get_all_products()

    for product in allproducts:
        if product["id"] == id:
            return product

    return HTTPException(status_code = 400, 
                        detail = {"error" : "Product not found fo this product"})


@productRout.post("/create")
def createNewProduct(product:CreateProduct):

    products = get_all_products()

    product = product.model_dump()
    next_id = max([p["id"] for p in products]) + 1
    product["id"] = next_id
    
    products.append(product)
    create_products(products)
    
    return {"message" : "New Product Created Successfully"}