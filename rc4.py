#!/usr/bin/env python3
"""RC4 stream cipher — zero deps."""
def rc4(key, data):
    S=list(range(256)); j=0
    for i in range(256):
        j=(j+S[i]+key[i%len(key)])%256; S[i],S[j]=S[j],S[i]
    i=j=0; out=[]
    for byte in data:
        i=(i+1)%256; j=(j+S[i])%256; S[i],S[j]=S[j],S[i]
        out.append(byte^S[(S[i]+S[j])%256])
    return bytes(out)

def test():
    key=b"Secret"; plain=b"Hello, World!"
    enc=rc4(key,plain); dec=rc4(key,enc)
    assert dec==plain; assert enc!=plain
    # Known test vector: key="Key", plaintext="Plaintext"
    enc2=rc4(b"Key",b"Plaintext")
    assert enc2==bytes([0xBB,0xF3,0x16,0xE8,0xD9,0x40,0xAF,0x0A,0xD3])
    print(f"RC4 roundtrip OK: {dec}"); print("All tests passed!")
if __name__=="__main__": test()
