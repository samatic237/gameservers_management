import secrets
import uuid

def generate_api_key():
    return str(uuid.uuid4())

key = generate_api_key()+"-"+generate_api_key()
print(key)  # Пример: "a1b2c3d4-e5f6-7890-1234-567890abcdef"