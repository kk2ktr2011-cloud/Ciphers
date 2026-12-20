plain_text = input("What Text Would You Like to Encrypt: ")

encrypted_list = []

plain_text = plain_text.upper()

for char in plain_text:
    if ord(char) < 65 or ord(char) > 90:
        encrypted_list.append(char)
    else:
        index = ord(char)
        index -= 65
        index = 25 - index
        index += 65
        encrypted_list.append(chr(index))

encrypted_word = "".join(encrypted_list) # Turns the List Into A String

print(f"Encrypted Text: {encrypted_word}.")
