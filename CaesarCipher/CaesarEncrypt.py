plaintext = input("Type in What You Want to Encrypt: ") # Asks the user for what their plaintext is
shift = int(input("What Should the Shift Value Be: "))

plaintext = plaintext.upper()

encrypted_list = []

for char in plaintext:
    if ord(char) < 65 or ord(char) > 90:
        index = char
        encrypted_list.append(index)
    else:
        index = ord(char)
        index -= 65
        index += shift
        index %= 26
        index += 65
        index = chr(index)
        encrypted_list.append(index)

encrypted_word = "".join(encrypted_list) # Turns the List Into A String

print(f"Encrypted Text {encrypted_word}.")