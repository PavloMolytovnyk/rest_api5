from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str):
    return pwd_context.hash(password)

fake_users = {
    "admin": {
        "username": "admin",
        "password": "$2b$12$rje4Evqy5c6H1vH3RXnT7OsiHf6az15et3SmvueGS1MkJQnuyJ4U6"  
    }
}