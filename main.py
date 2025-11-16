from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

# In-memory users
users = {
    "Ammad": {"pin": 4321, "bank_balance": 5000},
    "Ali": {"pin": 1234, "bank_balance": 2000},
    "Ahmed": {"pin": 2222, "bank_balance": 1000}
}

# Request models
class AuthRequest(BaseModel):
    name: str
    pin_number: int

class TransferRequest(BaseModel):
    sender_name: str
    receipents_name: str
    amount: int

app = FastAPI()

# ------------------- AUTHENTICATE -------------------
@app.post("/authenticate")
async def authenticate(request: AuthRequest):
    user = users.get(request.name)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user["pin"] != request.pin_number:
        raise HTTPException(status_code=401, detail="Invalid PIN")

    # Homework requirement: show bank_balance
    return {
        "message": "Authentication successful",
        "name": request.name,
        "bank_balance": user["bank_balance"]
    }


# ------------------- BANK TRANSFER -------------------
@app.post("/bank-transfer")
async def bank_transfer(request: TransferRequest):
    sender = users.get(request.sender_name)
    receiver = users.get(request.receipents_name)

    if not sender:
        raise HTTPException(status_code=404, detail="Sender not found")

    if not receiver:
        raise HTTPException(status_code=404, detail="Recipient not found")

    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="Invalid amount")

    if sender["bank_balance"] < request.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    # Deduct & Add
    sender["bank_balance"] -= request.amount
    receiver["bank_balance"] += request.amount

    return {
        "message": "Transfer successful",
        "sender_balance": sender["bank_balance"],
        "receiver_balance": receiver["bank_balance"]
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
