import socket
def decrypt(text,key):
    result=""
    j=0
    text=text.upper()
    key=key.upper()
    for ch in text:
        if ch.isalpha():
            val=(ord(ch)-65-(ord(key[j%len(key)])-65))%26
            result+=chr(val+65)
            j+=1
        else:
            result+=ch
    return result
receiver=socket.socket()
receiver.bind(("localhost",7000))
receiver.listen(1)
conn,addr=receiver.accept()
data=conn.recv(1024).decode()
ciphertext,key=data.split("|")
print("Receiver encrypted message:", ciphertext)
plaintext=decrypt(ciphertext,key)
print("Decrypted message:", plaintext)
conn.close()
receiver.close()

