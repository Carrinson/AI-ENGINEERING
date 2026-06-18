from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field, PositiveInt

class User(BaseModel):
    id: int
    name : str = "John Doe"
    signup_time: datetime | None
    tastes: dict[str, PositiveInt]



external_data = {
    'id': 123,
    'signup_time': '2019-06-01 12:22',
    'tastes': {
        'wine': 9,
        'cheese': 7,
        'cabbage': '1',
    },
}

user = User(**external_data)

# print(user.id) 

# print(user.model_dump())



# Deliverable
class Assitant(BaseModel):
    id: int
    messages: str
    model: str
    systempro: str
    max_tokens: int = Field(ge=1)
    temperature: float = Field(le=1, ge=0)

scheme1 = {
    'id': 1,
    'messages': "well",
    'model': "Gemini",
    'systempro': "you are a lawyer",
    'max_tokens': 20,
    'temperature': 0.5
}
scheme2 = {
    'id': 2,
    'messages': "well2",
    'model': "Claude",
    'systempro': "You are a doctor",
    'max_tokens': 20,
    'temperature': 0.5
}
scheme3 = {
    'id': 3,
    'messages': "well3",
    'model': "ChatGpt",
    'systempro': "You are a Accountant",
    'max_tokens': 40,
    'temperature': 0.5
}
scheme4 = {
    'id': 4,
    'messages': "well4",
    'model': "Claude",
    'systempro': "You are a Curator",
    'max_tokens': 30,
    'temperature': 0.5
}
scheme5 = {
    'id': 5,
    'messages': "well5",
    'model': "Claude",
    'systempro': "You are a doctor",
    'max_tokens': 20,
    'temperature': 0.5
}
scheme6 = {
    'id': 6,
    'messages': "well6",
    'model': "Claude",
    'systempro': "You are a doctor",
    'max_tokens': 20,
    'temperature': 0.5
}
scheme7 = {
    'id': 7,
    'messages': "well2",
    'model': "Claude",
    'systempro': "You are a doctor",
    'max_tokens': 10,
    'temperature': 0.5
}
scheme8 = {
    'id': 8,
    'messages': "well8",
    'model': "Claude",
    'max_tokens': 20,
    'systempro': "You are a doctor",
    'temperature': 0.5
}
scheme9 = {
    'id': 9,
    'messages': "well9",
    'model': "Claude",
    'systempro': "You are a doctor",
    'max_tokens': 20,
    'temperature': 0.5
}
scheme10 = {
    'id': 10,
    'messages': "well10",
    'model': "Claude",
    'systempro': "You are a doctor",
    'max_tokens': 20,
    'temperature': 0.5
}


assit1 = Assitant(**scheme1)
assit2 = Assitant(**scheme2)
assit3 = Assitant(**scheme3)
assit4 = Assitant(**scheme4)
assit5 = Assitant(**scheme5)
assit6 = Assitant(**scheme6)
assit7 = Assitant(**scheme7)
assit8 = Assitant(**scheme8)
assit9 = Assitant(**scheme9)
assit10 = Assitant(**scheme10)

# print(assit.id)
print(assit1.model_dump())
print(assit2.model_dump())
print(assit3.model_dump())
print(assit4.model_dump())
print(assit5.model_dump())
print(assit6.model_dump())
print(assit7.model_dump())
print(assit8.model_dump())
print(assit9.model_dump())
print(assit10.model_dump())
