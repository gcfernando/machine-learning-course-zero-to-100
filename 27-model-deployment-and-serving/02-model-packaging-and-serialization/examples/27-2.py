payload = 'weights-v1'
import hashlib
def digest(s):
    return hashlib.sha256(s.encode()).digest()
print(digest(payload)==digest('weights-v1'))
