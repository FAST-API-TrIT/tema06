
from passlib.context import CryptContext

pwd = CryptContext(schemes=["bcrypt"],deprecated="auto")
print(pwd.hash("user1"))
print(pwd.hash("admin"))
print("Backend:", pwd.handler("bcrypt").get_backend())
