import base64

def encode_base64(num: int) -> str:
    # convert int to bytes
    b = num.to_bytes((num.bit_length() + 7) // 8, 'big')
    return base64.urlsafe_b64encode(b).decode().rstrip('=')
