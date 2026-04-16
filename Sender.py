import socket
def encrypt(text,key):
    result=""
    j=0
    text=text.upper()
    key=key.upper()
    for ch in text:
        if ch.isalpha():
            val=(ord(ch)-65+(ord(key[j%len(key)])-65))%26
            result+=chr(val+65)
            j+=1
        else:
            result+=ch
    return result
text=input("Enter the message to be sent: ")
key=input("Enter the key: ")
ciphertext=encrypt(text,key)
data=ciphertext+"|"+key
print("Encrypted message:",ciphertext)
sender=socket.socket()
sender.connect(("localhost",7000))
sender.send(data.encode())
sender.close()
#msg=HELLO; key=KEY

