from pydantic import BaseModel, EmailStr, AnyUrl, Field

from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):

    name: Annotated[str, Field(max_length= 50, title = 'Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['shivansh', 'raj'])]
    
    email: EmailStr
    linkedin_url: AnyUrl

    age:int= Field(gt=0, lt=120)

    weight: Annotated[float, Field(gt=0, strict=True)]

    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]

    allergies: Annotated[Optional [List[str]], Field(default=None , max_items= 5)]

    contact_details: Dict[str,str]


def update_patient_data(patient : Patient):            # here patient is incoming data, and the Patient is its data type

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('Updated')

patient_info ={'name': 'shivansh','email':'abc@gmail.com', 'linkedin_url':'https://linkedin.com/18380','age':19, 'weight':76.4 ,'contact_details':{'phone':'2345244'}}


patient_obj= Patient(**patient_info)

update_patient_data(patient_obj)