from fastapi import FastAPI, status, Form, Body
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import uuid

print(uuid.uuid4())

app = FastAPI()

expenses = [
    {"id": "563aa866-5a6f-455f-8252-1172707e6ae2", "title": "apple", "cost": 19}
]


class ExpenseModel(BaseModel):
    title: str
    cost: int


@app.get("/")
async def expenses_list():
    return expenses


@app.post("/expenses")
async def expenses_create(request_data: ExpenseModel):
    expenses.append(
        {
            "id": str(uuid.uuid4()),
            "title": request_data.title,
            "cost": request_data.cost,
        }
    )

    return JSONResponse(
        {"detail": "expense added successfully"}, status_code=status.HTTP_201_CREATED
    )
