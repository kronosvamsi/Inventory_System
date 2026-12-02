""" -- Products Routes -- """

from fastapi.routing import APIRouter
from fastapi import Depends,status,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from schemas.products_schema import (
    ProductCreate,
    ProductResponse,
    ProductUpdate
)

from db.database import get_session
from services.products_service import ProductService
# from sqlalchemy import select
# from models.products import Product


router = APIRouter(
    prefix = "/products",
    tags = ["products"],
    dependencies = [] 
)


@router.get(
    "/", 
    response_model= list[ProductResponse]
)
async def get_products(db:Annotated[AsyncSession, Depends(get_session)]):
    return await ProductService.read_products(db)



@router.post(
    "/", 
    response_model = ProductResponse , 
    status_code = status.HTTP_201_CREATED
    )
async def new_product(product_data:ProductCreate,db:Annotated[AsyncSession, Depends(get_session)]):
    try:
        return await ProductService.create_product(db, product_data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )



@router.get(
    "/{id}", 
    response_model= ProductResponse
    )
async def get_product(db : Annotated[AsyncSession, Depends(get_session)], id:int):
    try:
        return await ProductService.read_product_byid(db, id)
    except ValueError as error:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = str(error)
        )


@router.patch(
    "/{id}", 
    response_model = ProductResponse
    )
async def update_product(id:int, product_data:ProductUpdate, db:Annotated[AsyncSession, Depends(get_session)]):
    try:
        return  await ProductService.update_product_byid(db,id,product_data)
    except ValueError as err:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= str(err)
        )


@router.delete(
    "/{id}"
    )
async def delete_product(id:int , db:Annotated[AsyncSession, Depends(get_session)]):
    try:
        return  await ProductService.delete_product_byid(db,id)
    except ValueError as err:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = str(err)
        )

