from pydantic import BaseModel, EmailStr,field_validator
from typing import List,Dict
class Patient(BaseModel):
    name:str
    age:int
    weight:float
    married:bool
    email:EmailStr
    allergies:List[str]
    contact:Dict[str,str]
    @field_validator('email')
    @classmethod
    def email(cls,value): # let say we are affiliated with certain bank and we want to check for their authorized employees
        valid_domain = ['hdfc.com','icici.com']
        domain = value.split('@')[-1]
        if domain not in valid_domain:
            raise ValueError('Not a valid domain')
        return value
    @field_validator('name')
    @classmethod
    def name(cls,value): #let say we want to transform name and want to return it in upper case 
        return value.upper()
    @field_validator('age',mode='after') # After means run the validator after pydantic has already parsed and validated the field
    @classmethod
    def age(cls,value): # checking if age is in the expected range or not
        if not  (0<value<100):
            raise ValueError('Age should be between 0 and 100')
        return value
def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print(patient.contact)
patient_info = {'name':'Aadish','age':21,'weight':72.06,'married':False,'email':'aadishsanghvi1008@hdfc.com','allergies': ['pollen', 'dust'], 'contact':{'phone':'2353462'}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)
