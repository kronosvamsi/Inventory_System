from pydantic import BaseModel, ConfigDict

class BaseStockRequest(BaseModel):
    product_id:int
    quantity:int

class ReceiveStockRequest(BaseStockRequest):
    reference_type : str | None = None
    reference_id :int | None = None

class SellStockRequest(BaseStockRequest):
    reference_type : str | None = None
    reference_id :int | None = None

class AdjustStockRequest(BaseModel):
    product_id:int
    new_quantity:int
    reference_type:str | None = None
    reference_id:int | None = None
    reason:str

class StockResponse(BaseModel):
    id : int
    product_id :int
    quantity_available :int
    reorder_level :int

    model_config = ConfigDict(from_attributes = True)

class StockConflictError(BaseModel):
    error: str
    msg: str
    quantity: int

"""" Check fields inherited """
# print(ReceiveStockRequest.model_fields.keys())
# print(SellStockRequest.model_fields.keys())
# print(AdjustStockRequest.model_fields.keys())