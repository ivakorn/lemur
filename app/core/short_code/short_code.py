import os
import string

#ALPHABET = string.digits + string.ascii_uppercase + string.ascii_lowercase  # 0-9A-Za-z
ALPHABET = "VBzEh6CyWSkr5UOQMx7v8KHqdj2NfLwoiAXDGl3cpnYPbFJg0eR4aT91smZIut"
BASE = len(ALPHABET)
CODE_LENGTH = 6
MAX_ID = BASE ** CODE_LENGTH
PRIME = 38_123_456_789
INVERSE_PRIME = pow(PRIME, -1, MAX_ID)

def encode_base62(num: int) -> str:
    if num < 0:
        raise ValueError("Base62 encodes non-negative integers")
    if num == 0:
        return ALPHABET[0]
    out = []
    while num:
        num, rem = divmod(num, BASE)
        out.append(ALPHABET[rem])
    return "".join(reversed(out))

def decode_base62(code: str) -> int:
    num = 0
    for ch in code:
        num = num * BASE + ALPHABET.index(ch)
    return num

def id_to_short_code(id_db: int) -> str:
    obfuscated = (id_db * PRIME) % MAX_ID
    return encode_base62(obfuscated)

def short_code_to_id(short_code: str) -> int:
    obfuscated = decode_base62(short_code)
    return (obfuscated * INVERSE_PRIME) % MAX_ID
