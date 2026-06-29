from fastapi import FastAPI
from typing import Optional
app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]
@app.get("/courses")
def display_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/search")
def courses_search(mode: Optional[str] = None, category: Optional[str] = None):
    if mode == None and category == None:
        return courses
    
    list_a =[]    
    list_b =[]    
    for c in courses:
        if c['mode'] == mode and c['category'] == category:
            list_a.append(c)
        
        elif c['mode'] == mode:
            list_b.append(c)
      
        elif c['category'] == category:
            list_b.append(c)

    if list_a:
        return {
            "message": "Tìm thấy khóa học",
            "data":list_a
        }
    if list_b:
        return {
            "message": "Tìm thấy khóa học",
            "data":list_b
        } 

    return {
        "message": "Không tìm thấy khóa học"
    }