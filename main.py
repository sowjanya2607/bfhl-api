from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import List

app = FastAPI()
# Root route
@app.get("/")
async def root():
    return {"message": "Welcome to Sowjanya's BFHL API. Use /bfhl for requests."}

# Input model
class InputData(BaseModel):
    data: List[str]
@app.get("/bfhl")
async def bfhl_status():
    return {
        "is_success": True,
        "message": "BFHL API is live and working!"
    }

@app.post("/bfhl")
async def bfhl(input_data: InputData):
    try:
        data = input_data.data

        even_numbers = []
        odd_numbers = []
        alphabets = []
        special_characters = []
        letters = []
        total_sum = 0

        for item in data:
            if item.isdigit():  # Number
                num = int(item)
                total_sum += num
                if num % 2 == 0:
                    even_numbers.append(item)
                else:
                    odd_numbers.append(item)
            elif item.isalpha():  # Alphabets
                alphabets.append(item.upper())
                letters.append(item)
            else:  # Special characters
                special_characters.append(item)

        # Concat string in reverse order with alternating caps
        concat_string = ""
        reverse_letters = "".join(letters)[::-1]
        for i, ch in enumerate(reverse_letters):
            concat_string += ch.upper() if i % 2 == 0 else ch.lower()

        response = {
            "is_success": True,
            "user_id": "sowjanya_gunturi_16072004",  
            "email": "sowjanyagunturi2004@email.com",           
            "roll_number": "22BCE9552",            
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string
        }
        return response

    except Exception as e:
        return {"is_success": False, "message": str(e)}