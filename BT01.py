from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class NewCourse(BaseModel):
    id: int
    code: str 
    name: str = Field(...,min_length=2)
    duration: int = Field(...,gt=0)
    fee: int = Field(...,ge=0)

@app.post("/courses")
def add_course(new_course: NewCourse):
    courses.append(new_course)
    return {
        "message": "Thêm khoá học thành công"
    }

@app.get("/courses")
def show_course(keyword: str = None, min_fee: int = None, max_fee: int = None):
    result = []

    for item in courses:
        if keyword:
            if keyword.lower() not in item["name"].lower() and keyword.lower() not in item["code"].lower():
                continue
        if min_fee is not None:
            if item["fee"] < min_fee:
                continue
        if max_fee is not None:
            if item["fee"] > max_fee:
                continue

        result.append(item)
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": result
    }

@app.get("/courses/{course_id}")
def show_course_detailz(course_id: int):
    for item in courses:
        if item["id"] == course_id:
            return {
                "message": "Tìm thấy thông tin",
                "data": item
            }
    raise HTTPException(status_code=404, detail="Không tìm thấy") 

@app.put("/courses/{course_id}")
def update_course(course_id: int, course_update: NewCourse):
    for item in courses:
        if item["id"] == course_id:
            item.update(course_update)
            return {
                "message": "Cập nhật thành công"
            }
    raise HTTPException(status_code=404, detail="Không tìm thấy") 

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for item in courses:
        if item["id"] == course_id:
            courses.remove(item)
            return {
                "message": "Xoá thành công"
            }
    raise HTTPException(status_code=404, detail="Không tìm thấy") 