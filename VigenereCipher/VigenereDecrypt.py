encryptedtext = input("What is the Text You Want to Decrypt: ") # From other program
key = input("What Was the Key Used to Encrypt: ") # Need to remember key

encrypted_list = []
key_list = []
decrypted_list = []

encryptedtext = encryptedtext.upper()
key = key.upper()

for char in encryptedtext:
    encrypted_list.append(char)

for char in key:
    key_list.append(char)

index_value = 0

for char in encrypted_list:
    index = key_list[(index_value  % len(key_list))]
    if ord(char) < 65 or ord(char) > 90:
        decrypted_list.append(char)
    else:
        temp_plaintext = ord(char)
        temp_key = ord(index)
        temp_plaintext -= 65
        temp_key -= 65
        temp_plaintext -= temp_key
        temp_plaintext %= 26
        temp_plaintext += 65
        encrypted_letter = chr(temp_plaintext)
        decrypted_list.append(encrypted_letter)
        index_value += 1 

decrypted_word = "".join(decrypted_list)

print(f"Decrypted Word: {decrypted_word}.")