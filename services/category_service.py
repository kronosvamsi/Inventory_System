"""   -- Categories Service --
** Its a service class for CRUD operations at categories endpoint

"""
from models.categories import Category
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate
)

from exceptions import CategoryDuplicateError,CategoryNotFoundError

class CategoryService():
    
    @staticmethod
    async def create_category(db:AsyncSession, category_data:CategoryCreate):
        async with db.begin():
        
            category_item = await db.scalar(select(Category).where(Category.name == category_data.name))
            
            if category_item :
                raise CategoryDuplicateError(message=f"The Category already exists",id = category_item.id)
            
            category = Category(
                name = category_data.name, 
                description = category_data.description
                )
            db.add(category)

            await db.flush()

        return category
    
    @staticmethod
    async def read_categories(db:AsyncSession):
        categories = await db.scalars(
            select(Category).order_by(Category.id)
            )
        
        return categories.all()
    
    @staticmethod
    async def read_categorybyId(db:AsyncSession, id:int):
        
        category = await db.scalar(
            select(Category).where(
                Category.id == id
                )
            )
        if not category:
            raise CategoryNotFoundError(message = "The Category doesnt exists",id = id)

        return category
   
   
    @staticmethod
    async def update_categorybyId(db:AsyncSession, id:int, update_category:CategoryUpdate):
        async with db.begin():
            category = await db.scalar(
                select(Category).where(
                    Category.id == id
                    )
                )
            if not category:
                raise CategoryNotFoundError(message = "The Category doesnt exists",id = id)
            
            update_data = update_category.model_dump( exclude_unset=True)
            
            for field,val in update_data.items():
                setattr(category,field,val)
            
        return category
    
    async def delete_categorybyId(db:AsyncSession, id:int):
        async with db.begin():
            category = await db.scalar(
                select(Category).where(
                    Category.id == id
                    )
                
                )
            if not category :
                raise CategoryNotFoundError(message = "The Category doesnt exists",id = id)
            
            await db.delete(category)
        
        return {"message":f"The Category with id {id} deleted successfully"}
