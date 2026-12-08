""" -- Categories Routes -- """

from fastapi.routing import APIRouter
from fastapi import Depends,status
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.category_schema import (CategoryCreate, CategoryResponse, CategoryUpdate, CategoryConflictError)
from db.database import  get_session
from services.category_service import CategoryService


router = APIRouter(
    prefix = "/categories",
    tags = ["categories"],
    dependencies=[]
)

CATEGORY_ERROR = {
    409:{
        "model" : CategoryConflictError,
        "description" : "The Category Operation conflict with Database rules"
    }
 
}
CATEGORY_NOT_FOUND = {
       404:{
        "model":CategoryConflictError,
        "description":"The Category Operation conflict with Business rules"
    }
}

@router.post("/",

response_model = CategoryResponse,
status_code = status.HTTP_201_CREATED,
responses=CATEGORY_ERROR
)
async def new_category(inputcategory:CategoryCreate, 
                 session:Annotated[AsyncSession, Depends(get_session)]
                 ):
    return  await CategoryService.create_category(session, inputcategory)

@router.get("/",
response_model = list[CategoryResponse],
responses= CATEGORY_ERROR

)
async def get_categories(session:Annotated[AsyncSession, Depends(get_session)]):
    
    return  await CategoryService.read_categories(session)

@router.get(
    "/{id}",
    response_model = CategoryResponse,
    responses= CATEGORY_NOT_FOUND
)
async def get_category(id:int, session:Annotated[AsyncSession, Depends(get_session)]):

    return await CategoryService.read_categorybyId(session,id)

@router.patch(
    "/{id}",
    response_model = CategoryResponse,
    responses= CATEGORY_NOT_FOUND
)
async def update_category(id:int,inputCategory:CategoryUpdate, 
                    session:Annotated[AsyncSession, Depends(get_session)]):
                    return await CategoryService.update_categorybyId(session, id, inputCategory)

@router.delete(
    "/{id}",
    responses= CATEGORY_NOT_FOUND
)
async def delete_category(id:int,session:Annotated[AsyncSession, Depends(get_session)]):

    return  await CategoryService.delete_categorybyId(session,id)

