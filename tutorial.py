#Q1
def print_item_price(price_map, item_name):
   
    if item_name in price_map:
        print(f"{item_name} costs {price_map[item_name]}")
    else:
        print(f"{item_name} not found")

#Q2
print_item_price({"bread": 280, "milk": 220, "eggs": 450}, "bread")
print_item_price({"bread": 280, "milk": 220, "eggs": 450}, "cheese")

def set_student_score(scores, name, score):
    scores[name] = score
    print(scores)

scores = {"Kai": 64, "Zara": 91}

set_student_score(scores, "Kai", 70)
set_student_score(scores, "Mia", 88)


#Q3) 
def count_codes(codes):
    freq = {}
    for code in codes:
       
        freq[code] = freq.get(code, 0) + 1
    print(freq)


count_codes(["OK", "OK", "FAIL", "OK", "WARN", "FAIL"])


#Q4)
from pydantic import BaseModel, Field

class Reading(BaseModel):
    device_id: str
    temperature: float
    humidity: float
    battery: int = Field(..., ge=0, le=100)

from pydantic import ValidationError

def validate_reading(data):
    try:
        reading = Reading(**data)  
        print("VALID")
        print(reading)
    except ValidationError as e:
        print("INVALID")
        print(e)

validate_reading({
  "device_id": "esp32-1",
  "temperature": 28.7,
  "humidity": 61.2,
  "battery": 88
})

validate_reading({
  "device_id": "esp32-1",
  "temperature": "hot",
  "humidity": 61.2,
  "battery": 180
})


