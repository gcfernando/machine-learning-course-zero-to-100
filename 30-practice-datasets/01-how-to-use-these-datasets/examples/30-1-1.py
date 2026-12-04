content = 'a,b'
from hashlib import sha256
print(sha256(content.encode()).digest()==sha256(b'a,b').digest())
