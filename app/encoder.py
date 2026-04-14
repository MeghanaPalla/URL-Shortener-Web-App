import base64

def encode_base64(num: int) -> str:
    if num == 0:
        return "AA"  # or encode b'\x00'
    # convert int to bytes
    b = num.to_bytes((num.bit_length() + 7) // 8, 'big')
    return base64.urlsafe_b64encode(b).decode().rstrip('=')
