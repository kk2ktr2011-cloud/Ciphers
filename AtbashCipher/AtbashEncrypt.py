plain_text = input("What Text Would You Like to Encrypt: ")

encrypted_list = []

plain_text = plain_text.upper()

for char in plain_text:
    if ord(char) < 65 or ord(char) > 90:
        encrypted_list.append(char)
        