from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from database import Base, engine
from fastapi import FastAPI
import models

# Bazada jadvallarni avtomatik yaratish
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Akfa Pro API", description="Deraza va eshiklar narxini hisoblovchi backend")

# 1. Mijoz yuboradigan ma'lumotlar shabloni (Validatsiya)
class OrderRequest(BaseModel):
    customer_name: str = Field(..., min_length=2, example="Mirahror")
    phone: str = Field(..., pattern=r"^\d{9}$", example="901234567")
    product_type: int = Field(..., ge=1, le=3, description="1: Deraza, 2: Eshik, 3: Vitraj")
    width: float = Field(..., gt=0, example=2.0)
    height: float = Field(..., gt=0, example=2.0)
    color: int = Field(..., ge=1, le=4, description="1: Oq, 2: Mokriy asfalt, 3: Yodviy, 4: Oltin dub")
    mechanism: int = Field(..., ge=1, le=5, description="1-4: Oddiy, 5: Slojniy")

# 2. Asosiy sahifa
@app.get("/")
async def home():
    return {"status": "Akfa Pro API ishlamoqda!", "docs": "/docs sahifasiga o'ting"}

# 3. Narx hisoblovchi POST endpoint
@app.post("/calculate")
async def calculate_price(order: OrderRequest):
    # Mahsulot bazaviy narxlari (1 kv.m uchun)
    base_prices = {1: 800_000, 2: 950_000, 3: 950_000}
    product_names = {1: "Deraza", 2: "Eshik", 3: "Vitraj / Rom"}
    
    # Rang qo'shimchalari (1 kv.m uchun)
    color_surcharges = {1: 0, 2: 200_000, 3: 250_000, 4: 300_000}
    color_names = {1: "Oq", 2: "Qora (Mokriy asfalt)", 3: "Jigarrang (Yodviy)", 4: "Oltin dub"}
    
    # Yuza va narxni hisoblash
    area = round(order.width * order.height, 2)
    base_rate = base_prices[order.product_type] + color_surcharges[order.color]
    total_price = area * base_rate
    
    # Agar "Slojniy" (5) tanlansa, +150,000 qo'shiladi
    if order.mechanism == 5:
        total_price += 150_000

    return {
        "customer": f"{order.customer_name} (+998{order.phone})",
        "product": product_names[order.product_type],
        "dimensions": f"{order.width}m x {order.height}m ({area} kv.m)",
        "color": color_names[order.color],
        "mechanism_code": order.mechanism,
        "total_price_uzs": int(total_price)
    }