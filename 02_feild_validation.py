from pydantic import BaseModel, Field, EmailStr, AnyUrl, field_validator

from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]


    @field_validator('email')
    @classmethod
    def email_validation(cls,value):

        valid_domains= ['hdfc.com', 'icici.com']

        # ex, : abc@gamil.com

        domain_name= value.split('@')[-1]


        if domain_name not in valid_domains:
            raise ValueError(" not a valid domain")
        
        return value
    


    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    


    @field_validator('age' , mode='after')
    @classmethod
    def validation_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError("Age should be beetween 0 and 100")
        


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'shiv', 'email':'abc@icici.com', 'age': '24', 'weight': 75.2, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info) # validation -> type coercion

update_patient_data(patient1)




