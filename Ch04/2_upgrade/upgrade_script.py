ciphertext = "vhixoieemksktorywzvhxzijqni"

print(f"Cipher text is `{ciphertext}`")

key = "caesar"
print(f"Using `{key}` as key")

decrypted_message = []

for i in range(len(ciphertext)):

    # extract character using modular arithmetic
    char = key[i % len(key)]
    # get its the shifted amount
    shift = ord(char)- ord('a')

    # take numerical value 
    cipher_val = ord(ciphertext[i]) - ord('a')
    # apply decryption formula: P = (C - k) % 26 
    decrypted_val = (cipher_val - shift) % 26

    # convert to ASCII and append to result
    decrypted_char = chr(decrypted_val + ord('a')) 
    decrypted_message.append(decrypted_char) 

flag = "".join(decrypted_message)    

print(f"\nFlag -> SPRITZ{{{flag}}}") 

