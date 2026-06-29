from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(
    keyword: Optional[str] = None,
    max_price: Optional[float] = None
):
    # 1. Xử lý bẫy dữ liệu: giá tối đa không được âm
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="max_price không được âm")

    results = products

    # 2. Lọc theo keyword nếu người dùng có truyền (không phân biệt hoa thường)
    if keyword:
        results = [p for p in results if keyword.lower() in p["name"].lower()]

    # 3. Lọc theo mức giá tối đa nếu người dùng có truyền
    if max_price is not None:
        results = [p for p in results if p["price"] <= max_price]
    
    # 4. Trả về kết quả đúng cấu trúc message và data theo phong cách của bạn
    return {
        "message": "Tìm kiếm và lọc sản phẩm thành công",
        "data": results
    }