#Chỉ ra lỗi bằng test case cụ thể
# Test case 1: Kiểm tra trường hợp trùng mã sản phẩm SP001
# Dữ liệu gửi lên: {"code": "SP001","name": "Laptop HP","price": 18000000,"stock": 5}
# Kết quả hiện tại
# API vẫn tạo thành công sản phẩm mới mặc dù trong hệ thống đã tồn tại sản phẩm có mã SP001.
# Kết quả đúng mong muốn
# API phải từ chối yêu cầu và trả về lỗi:
# {"detail": "Product code already exists"}
# Lỗi phát hiện
# API chưa kiểm tra xem mã sản phẩm đã tồn tại trước khi thêm sản phẩm mới, dẫn đến nhiều sản phẩm có cùng mã.
# Test case 2: Kiểm tra trường hợp trùng mã sản phẩm SP002
# Dữ liệu gửi lên
# {"code": "SP002","name": "Mouse Asus","price": 250000,"stock": 20}
# Kết quả hiện tại
# API vẫn tạo thành công một sản phẩm mới có mã SP002, mặc dù mã này đã có trong danh sách sản phẩm.
# Kết quả đúng mong muốn
# API phải trả về lỗi:
# {"detail": "Product code already exists"}
# và không thêm sản phẩm vào danh sách.
# Lỗi phát hiện
# Chương trình không thực hiện kiểm tra tính duy nhất của trường code, khiến dữ liệu bị trùng lặp, gây 
# khó khăn trong việc tìm kiếm, cập nhật và quản lý sản phẩm

#Phần code:
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):

    for p in products:
        if p["code"] == product.code:
            raise HTTPException(
                status_code=400,
                detail="Product code already exists"
            )

    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }

    products.append(new_product)

    return {
        "message": "Create product successfully",
        "data": new_product
    }