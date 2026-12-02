"""  Products Table """

from datetime import datetime
from sqlalchemy import String, Integer, Numeric, ForeignKey, DateTime, func
from sqlalchemy.orm import  mapped_column, Mapped,relationship
from db.base import Base

class Product(Base):
    __tablename__ = "products"
    
    id:Mapped[int] =   mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    
    name:Mapped[str] = mapped_column(String(100),nullable=False)
    
    category_id:Mapped[int] = mapped_column(ForeignKey("categories.id"),nullable=False)
    
    sku:Mapped[str] =  mapped_column(String(50), unique=True, nullable = False)
    
    price:Mapped[float] = mapped_column(Numeric(10,2), nullable= False)
    
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default= func.now(), nullable = False)
    
    ## relationships
    category = relationship(
        "Category",
        back_populates="products"
    )

    orders = relationship(
        "Order",
        back_populates="product"
    )

    in_stock = relationship(
        "InventoryTransaction",
        back_populates="product"
    )
    inventory =     relationship("Inventory", back_populates="product",uselist=False, 
    cascade="all, delete-orphan",
    passive_deletes=True)

    purchase_order = relationship("PurchaseOrder",back_populates="product")

    sales_order =   relationship("SalesOrder" , back_populates="product")

