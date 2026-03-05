# computed feild are used to create new feilds, which are derived from existing one

from pydantic import BaseModel, EmailStr, AnyUrl, Field, computed_field

from typing import List, Annotated, Dict, Optional



class Patient(BaseModel):

    name : Annotated[str, Field(max_length=50, description='Enter the name of the Patient')]
    
    email: EmailStr
    age: int
    weight: float # kg
    height: float # meter

    married: bool
    allergies: Annotated[List[str], Field(max_length=3)]= None
    contact_details: Dict[str, str]
 
    @computed_field
    @property
    def bmi(self) ->float:
        bmi= round( self.weight / (self.height)**2 , 2)
        return bmi
    


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('BMI', patient.bmi)
    print('updated')

patient_info = {'name':'Alex', 'email':'abc@gmail.com', 'age': '48', 'weight': 75.2, 'height': 1.72, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462', 'emergency':'235236'}}

patient1 = Patient(**patient_info) 

update_patient_data(patient1)

