plaintext = input("What is the Text You Want to Encrypt: ")
key = input("What Key Will Be Used: ")

plaintext_list = []
key_list = []

for char in plaintext:
    plaintext_list.append(char)

for char in key:
    key_list.append(char)

