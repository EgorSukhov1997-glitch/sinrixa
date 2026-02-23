from jose import jwt
from datetime import datetime, timedelta

SECRET = "SINRIXA_SECRET_KEY"

def create_token(username):
    payload = {
        "sub": username,
        "exp": datetime.utcnow() + timedelta(days=7)
    }
    return jwt.encode(payload, SECRET, algorithm="HS256")
