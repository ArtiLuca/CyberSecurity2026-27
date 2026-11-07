#!/usr/bin/env python3
import random
import sys
import time

# Read encrypted message bytes
with open("top_secret", "rb") as file:
    c = file.read()

# Compute timestamp length dynamically
timestamp_length = 0
for i in reversed(range(len(c))):
    decrypted_byte = c[i]
    xor_byte = decrypted_byte ^ 0x88
    decrypted_char = chr(xor_byte)

    # check if valid timestamp value
    if decrypted_char.isdigit() or decrypted_char == '.':
        timestamp_length += 1
    else: 
        break    

# Slice into encrypted message and encrypted timestamp, based on message length
message_length = len(c) - timestamp_length
encrypted_message = c[:message_length]
encrypted_timestamp = c[message_length:]

# Determine curr_time used by XORing encrypted timestamp with 0x88
timestamp_list = []
for t in encrypted_timestamp:
    timestamp_list.append(t ^ 0x88)

# Convert to bytes and use it as seed for PRNG
curr_time = bytes(timestamp_list)
random.seed(curr_time)

# Use PRNG to reconstruct the original key 
key = []
for i in range(message_length):
    key.append(random.randrange(256))

# XOR the reconstructed key with the encrypted message to decrypt the cipher
plaintext_list = []
for i in range(message_length):
    key_byte = key[i]
    msg_byte = encrypted_message[i]
    xor_byte = key_byte ^ msg_byte
    plaintext_list.append(chr(xor_byte))

recovered_plaintext = "".join(plaintext_list)

print(f"Recovered plaintext: {recovered_plaintext}")
