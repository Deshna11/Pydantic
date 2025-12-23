# nested models are used when one object naturally contains another object. Example:
from pydantic import BaseModel
class Address(BaseModel):
    state:str
    city:str
    pin:str
class Patient(BaseModel):
    name:str
    age:int
    address:Address
address_dict = {'state': 'Madhya Pradesh','city':'Indore','pin':'450000'}
address1 = Address(**address_dict)
patient_dict = {'name':'Aadish','age':21,'address':address1}
patient1 = Patient(**patient_dict)
temp = patient1.model_dump() # its type would be python dictionary but if we want in json we can use model_dump_json()
print(temp)