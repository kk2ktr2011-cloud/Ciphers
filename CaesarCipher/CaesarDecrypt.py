encrypted_text = input("What is the Encrypted Text: ") # Text From Previous Program
shift = int(input("What was the Shift of the Cipher: ")) # Entered as Positive Integer

encrypted_text = encrypted_text.upper()

plaintext_list = []

for char in encrypted_text:
    if ord(char) < 65 or ord(char) > 90:
        index = char
        plaintext_list.append(index)
    else:
        index = ord(char)
        index -= 65
        index -= shift
        index %= 26
        index += 65
        index = chr(index)
        plaintext_list.append(index)

encrypted_word = "".join(plaintext_list) # Turns the List Into A String

print(f"Encrypted Text {encrypted_word}.")