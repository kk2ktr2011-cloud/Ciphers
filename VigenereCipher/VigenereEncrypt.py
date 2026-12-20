plaintext = input("What is the Text You Want to Encrypt: ")
key = input("What Key Will Be Used: ")

plaintext_list = []
key_list = []
encrypted_list = []

plaintext = plaintext.upper()
key = key.upper()

for char in plaintext:
    plaintext_list.append(char)

for char in key:
    key_list.append(char)

index_value = 0

for char in plaintext_list:
    index = key_list[(index_value  % len(key_list))] # Loops Index Around In Case Index > len(list)
    if ord(char) < 65 or ord(char) > 90: # For Non-Characters
        encrypted_list.append(char)
    else:
        temp_plaintext = ord(char)
        temp_key = ord(index)
        temp_plaintext -= 65
        temp_key -= 65
        temp_plaintext += temp_key # Flips for Decryption
        temp_plaintext %= 26
        temp_plaintext += 65
        encrypted_letter = chr(temp_plaintext)
        encrypted_list.append(encrypted_letter)
        index_value += 1 

encrypted_word = "".join(encrypted_list) # Adds All List Characters Together Into A String

print(f"Encrypted Word: {encrypted_word}.")