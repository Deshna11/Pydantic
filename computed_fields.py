# computed_field is used when a field is NOT provided by the user but is DERIVED from other fields.
from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict
class Patient(BaseModel):
    name:str
    age:int
    weight:float
    married:bool
    email:EmailStr
    height:float
    allergies:List[str]
    contact:Dict[str,str]
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print(patient.contact)
    print('BMI',patient.bmi)
patient_info = {'name':'Aadish','age':21,'weight':72.06,'height':1.82,'married':False,'email':'aadishsanghvi1008@hdfc.com','allergies': ['pollen', 'dust'], 'contact':{'phone':'2353462'}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)