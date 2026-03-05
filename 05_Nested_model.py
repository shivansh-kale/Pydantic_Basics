from pydantic import BaseModel


class Address( BaseModel):

    city: str
    state: str
    pincode: str

class Patient( BaseModel):

    name: str
    gender:str
    age: int
    address:Address


address_info = {'city':'Pune', 'state':'Maharashtra', 'pincode':'413801'}

address_obj = Address(**address_info)


patient_dict = {'name': 'Bravo', 'gender': 'male', 'age': 35, 'address': address_obj}

patient1 = Patient(**patient_dict)

temp = patient1.model_dump()

print(temp)

print(type(temp))




