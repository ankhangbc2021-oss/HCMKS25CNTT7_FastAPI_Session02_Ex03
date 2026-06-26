"""
Phân tích yêu cầu từ bài tập
Input: Danh sách sinh viên với các thuộc tính id, name, status.

Output mong muốn: JSON object gồm hai phần:

message: thông báo tình trạng dữ liệu.

data: danh sách sinh viên có status == "active".

Điều kiện lọc: chỉ lấy những sinh viên có trạng thái "active".

Các bước xử lý API GET /students/active:

Duyệt qua danh sách students.

Lọc ra các phần tử có status == "active".

Nếu danh sách rỗng → trả về { "message": "Không có sinh viên đang học", "data": [] }.

Nếu có dữ liệu → trả về { "message": "Danh sách sinh viên đang học", "data": [...] }.

Triển khai code với
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"},
]


@app.get("/students/active")
def get_active_students():
    active_students = [s for s in students if s["status"] == "active"]
    if not active_students:
        return {"message": "Không có sinh viên đang học", "data": []}
    return {"message": "Danh sách sinh viên đang học", "data": active_students}
