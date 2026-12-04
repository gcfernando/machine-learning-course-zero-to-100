payload = '1,2'
import hashlib
def key(x):
    return hashlib.sha256(x.encode()).hexdigest()
print(key(payload)==key('1,2'))
