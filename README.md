## Project Reference
Book: https://ai-native.panaversity.org/  
Repo: https://github.com/jawwad-ali/Sunday-Afternoon-Q4

## GEMINI-CLI Basic Commands
/auth  
/memory  
/clear  
/model  

## Memory / Context
This file controls the rules for this specific project.
memory = context = GEMINI.md

## Levels of GEMINI.md
- Root Level (Global)
- Project Level (this file)
- Module Level (feature based)

## Tech Stack
- FastAPI  
- Python  
- Uvicorn  
- Pydantic  
- Single-file structure (main.py only)  
- In-memory users database  

![Screenshot](public/p1.png)


## Project Rules
- All logic must stay inside main.py  
- No models.py or database.py  
- Use Pydantic for request validation  
- Use HTTPException for errors  
- Code must be simple and clean    

## FastAPI Instructions
Run server:
uv run uvicorn main:app --reload

![Screenshot](public/p2.png)

Docs:
- http://localhost:8000  
- http://localhost:8000/docs  

## Endpoints Required

### 1. /authenticate
- Input: username, pin  
- Validate user + pin  
- Return success + user info  

### 2. /bank-transfer
- Input: from_user, to_user, amount, pin  
- Check users  
- Check pin  
- Check balance  
- Deduct from sender  
- Add to receiver  

### 3. /deposit
- Input: username, amount, pin  
- Validate user  
- Update balance  
- Return updated balance  

## Testing Instructions
Use Swagger UI:  
1. Open docs  
2. Expand endpoint  
3. Try it out  
4. Execute  

## In-Memory Database Structure
users = {
"Ammad": {"pin": 1234, "bank_balance": 5000},
"Ali": {"pin": 4321, "bank_balance": 1000}
}

## Gemini CLI Rules
- No extra files  
- No ORM  
- No folder-based structure  
- Must generate complete working FastAPI code  
- Must follow this GEMINI.md strictly  


