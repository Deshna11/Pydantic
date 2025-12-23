# model_validator is used when validation depends on multiple fields together, not just one field
# Like in following code contact depends on the age:
from pydantic import BaseModel, EmailStr, model_validator
from typing import List,Dict
class Patient(BaseModel):
    name:str
    age:int
    weight:float
    married:bool
    email:EmailStr
    allergies:List[str]
    contact:Dict[str,str]
    @model_validator(mode='after') # After means run the validator after pydantic has already parsed and validated the field
    @classmethod
    def emergency(cls,model):
        if model.age >60 and 'emergency' not in model.contact:
            raise ValueError('Patient has age more than 60 so should have emergency contact')
        return model
def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print(patient.contact)
patient_info = {'name':'Aadish','age':61,'weight':72.06,'married':False,'email':'aadishsanghvi1008@hdfc.com','allergies': ['pollen', 'dust'], 'contact':{'phone':'2353462', 'emergency':'2353462'}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)
