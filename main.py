from fastapi import FastAPI
# from routers.carts import carts_router
# from routers.products import products_router
from routers.users import users_router


app = FastAPI(title='Korzinka 🛒 API', docs_url='/')



# app.include_router(carts_router, tags=["Carts"], prefix='/carts')
# app.include_router(products_router, tags=["Products"], prefix='/products')
app.include_router(users_router, tags=["Users"], prefix='/users')

