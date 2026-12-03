""" Inventory API endpoints """

from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_session
from schemas.inventory_schema import (
    ReceiveStockRequest, 
    SellStockRequest, 
    AdjustStockRequest,
    StockResponse
)
from schemas.inventory_schema import StockConflictError
from services.inventory_service import InventoryService


router = APIRouter(
    prefix = "/inventory",
    tags=["inventories"],
    dependencies=[],
    
)

STOCK_CONFLICT_RESPONSE = {
    409:{
        "model": StockConflictError,
        "description": "Stock operation conflicts with business rules"
    }
}

@router.post("/receive", responses=STOCK_CONFLICT_RESPONSE)
async def receive_stock(request:ReceiveStockRequest, db:AsyncSession = Depends(get_session)):
    service = InventoryService()
    result = await service.receive_stock(db,request)
    return {"message":result}

@router.post("/send" , responses = STOCK_CONFLICT_RESPONSE)
async def send_stock(request:SellStockRequest, db:AsyncSession = Depends(get_session)):
    service = InventoryService()
    result = await service.sell_stock(db, request)
    return {"message":result}

@router.post("/adjust",  responses = STOCK_CONFLICT_RESPONSE)
async def adjust_stock(request:AdjustStockRequest, db:AsyncSession = Depends(get_session)):
    service = InventoryService()
    result = await service.adjust_stock(db,request)
    return {"message":result}

@router.get("/all", response_model = list[StockResponse])
async def inventory(db:AsyncSession = Depends(get_session)):
    return await InventoryService.get_inventory_items(db)