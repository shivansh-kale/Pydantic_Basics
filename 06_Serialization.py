from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str = 'Male'
    age: int
    address: Address

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)

temp = patient1.model_dump(exclude_unset=True)

print(temp)
print(type(temp))



#Serialization means converting a Pydantic model (Python object) into a format that can be stored or sent somewhere, usually a dictionary or JSON.

#patient → Pydantic model

#model_dump() → serialization

#Result → Python dictionary



"""
| Method              | Converts to       |   dtype     |
| ------------------- | ----------------- | ----------- |
| `model_dump()`      | Python dictionary |  Dict       |
| `model_dump_json()` | JSON string       |   str       |
"""

