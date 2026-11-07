import base64

# Exercise input
original_data = "El Psy Congroo"
encrypted_data = "IFhiPhZNYi0KWiUcCls="
encrypted_flag = "I3gDKVh1Lh4EVyMDBFo="

# Encode original data into UTF-8 bytes
data_bytes = original_data.encode('utf-8')

# Decode encrypted data/flag from Base64
enc_data_bytes = base64.b64decode(encrypted_data)
enc_flag_bytes = base64.b64decode(encrypted_flag)

# Recover key used by XORing original data with encrypted data
key = []
clean_key = []
for i in range(len(data_bytes)): 
    data_byte = data_bytes[i]
    enc_byte = enc_data_bytes[i]
    xor_byte = data_byte ^ enc_byte
    key.append(xor_byte)
    clean_key.append(chr(xor_byte))

# Cleanup recovered key
clean_key = "".join(clean_key)

# Only use the repeating secret key
secret_key = key[:4]

# Recover original flag by XORing encrypted flag with secret key found
flag = []
for i in range(len(enc_flag_bytes)):
    flag_byte = enc_flag_bytes[i]

    # modulo operator to wrap around key length
    key_byte = secret_key[i % len(secret_key)]
    xor_byte = flag_byte ^ key_byte
    flag.append(chr(xor_byte))

# Cleanup recovered flag
clean_flag = "".join(flag)
print(f"Recovered Flag : {clean_flag}")    
print(f"Recovered Key  : {clean_key}")
print(f"Secret Key     : {clean_key[:len(secret_key)]}")

# Print final flag 
final_flag = clean_flag.split('=')[+1].strip()
print(f"\nFinal flag is `{final_flag}`")


    