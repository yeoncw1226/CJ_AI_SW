from pydantic import BaseModel

class User(BaseModel):
    name:str
    age :int

user = User(name = '홍길동',age='24')
print(user.name)
print(user.age)