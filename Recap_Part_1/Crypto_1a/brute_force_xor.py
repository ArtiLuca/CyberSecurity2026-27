# letters of the alphabet (key sample)
letters = b'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
# crib (known plaintext string)
crib = b'spritz{'

# read encrypted file as binary stream
with open("encrypted_message", "rb") as file:
    ciphertext = file.read()

# test each pair (a,b) in letters; 52^2 possibilities
for a in letters:
    for b in letters:
        key = bytes([a,b])

        # list for decrypted result
        decrypted = []
        # iterate and wrap over key length 
        for i in range(len(ciphertext)):
            enc_byte = ciphertext[i]        # take ciphertext byte
            key_byte = key[i % 2]           # take key byte, wrapping over its length
            xor_byte = enc_byte ^ key_byte  # xor encrypted byte with key byte
            decrypted.append(xor_byte)      # append to list

        # turn into plaintext
        plaintext = bytes(decrypted)

        # check if crib is present
        if crib in plaintext:
            # if found, print key followed by recovered plaintext
            print(f"Found crib using key: ['{key.decode('ascii')}']\n")
            print("Recovered plaintext:\n\n")
            print(plaintext.decode('utf-8'))
            exit()


# otherwise             
print("Search yielded no results...")                



