encrypted_text = input("What Text Would You Like to Decrypt: ") # From the Other Program

plaintext_list = []

encrypted_text = encrypted_text.upper()

for char in encrypted_text:
    if ord(char) < 65 or ord(char) > 90:
        plaintext_list.append(char)
    else:
        index = ord(char)
        index -= 65
        index = 25 - index
        index += 65
        plaintext_list.append(chr(index))

decrypted_word = "".join(plaintext_list) # Turns the List Into A String

print(f"Decrypted Text: {decrypted_word}.")
