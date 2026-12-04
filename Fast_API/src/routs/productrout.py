from fastapi import APIRouter, HTTPException, BackgroundTasks   
from src.utils.utils import get_all_products, create_products, simple_send
from src.DTOs.productschema import CreateProduct, UpdateProduct, OrderSchema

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


@productRout.put("/update/{id}")
def updateproduct(product:UpdateProduct, id:int = None):

    if not id:
        return HTTPExeption(status_code=400, detail = {"error" : "Product ID required"})

    #oneProduct = None
    allproduct = get_all_products()

    for index, p in enumerate(allproduct):
        if p["id"] == id:

            changes = {}
            for k, v in product.model_dump().items():
                if v is not None:
                    changes[k] = v

            allproduct[index] = {"id":id, **p, **changes}


            create_products(allproduct)
            return {"message" : "Product Updated Successfully"}

    return HTTPExeption(status_code=400, detail = {"error" : "Product ID not found !"})



@productRout.delete("/delete/{id}")
def deleteproduct(id:int = None):
    if not id:
        return HTTPExeption(status_code=400, detail = {"error" : "Product ID required"})

    #oneProduct = None
    allproduct = get_all_products()

    for index, p in enumerate(allproduct):
        if p["id"] == id:

            allproduct.pop(index)
            create_products(allproduct)
            return {"message" : "Product Deleted Successfully"}

    return HTTPExeption(status_code=400, detail = {"error" : "Product ID not found !"})






@productRout.post("/order")
async def placeorder(OrderDetails : OrderSchema, bgtask:BackgroundTasks):

    count = OrderDetails.count
    product_id = OrderDetails.product_id
    email = OrderDetails.email

    oneproduct = None
    allproduct = get_all_products()
    for index, p in enumerate(allproduct):
        if p["id"] == product_id:
            oneproduct = p
            break

    if not oneproduct:
        return HTTPException(status_code=400, detail = {"error" : "Product ID not found !"})

    if oneproduct["stock"] < count:
        return HTTPException(status_code=400, detail = {"error" : "Product out of stock"})

    bgtask.add_task(simple_send, email)
    # await simple_send(email)

    return {"message" : "Order Placed Successfully"}
    

